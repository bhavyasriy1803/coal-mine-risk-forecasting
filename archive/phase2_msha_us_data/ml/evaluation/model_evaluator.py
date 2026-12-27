"""Model evaluation: accuracy, precision, recall, F1, AUC, confusion matrix."""

import pandas as pd
import numpy as np
import os
import json
import logging
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score
)

logger = logging.getLogger(__name__)

LABEL_NAMES = ['Low', 'Medium', 'High']

def evaluate_model(model, X_test, y_test, model_name: str) -> dict:
    """Evaluate a model on the test set. Returns dict of all classification metrics."""
    logger.info(f"Evaluating {model_name}...")
    
    # Predictions
    y_pred = model.predict(X_test)
    
    # Probabilities (for AUC)
    try:
        y_prob = model.predict_proba(X_test)
        has_proba = True
    except AttributeError:
        has_proba = False
        y_prob = None
    
    # Core metrics
    metrics = {
        'model_name': model_name,
        'accuracy': accuracy_score(y_test, y_pred),
        'precision_macro': precision_score(y_test, y_pred, average='macro', zero_division=0),
        'precision_weighted': precision_score(y_test, y_pred, average='weighted', zero_division=0),
        'recall_macro': recall_score(y_test, y_pred, average='macro', zero_division=0),
        'recall_weighted': recall_score(y_test, y_pred, average='weighted', zero_division=0),
        'f1_macro': f1_score(y_test, y_pred, average='macro', zero_division=0),
        'f1_weighted': f1_score(y_test, y_pred, average='weighted', zero_division=0),
    }
    
    # Per-class metrics
    for avg in [None]:
        prec = precision_score(y_test, y_pred, average=None, zero_division=0)
        rec = recall_score(y_test, y_pred, average=None, zero_division=0)
        f1 = f1_score(y_test, y_pred, average=None, zero_division=0)
        
        for i, label in enumerate(LABEL_NAMES):
            if i < len(prec):
                metrics[f'precision_{label}'] = prec[i]
                metrics[f'recall_{label}'] = rec[i]
                metrics[f'f1_{label}'] = f1[i]
    
    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    metrics['confusion_matrix'] = cm.tolist()
    
    # ROC-AUC (one-vs-rest)
    if has_proba and y_prob is not None:
        try:
            auc = roc_auc_score(y_test, y_prob, multi_class='ovr', average='macro')
            metrics['roc_auc_macro'] = auc
            
            auc_weighted = roc_auc_score(y_test, y_prob, multi_class='ovr', average='weighted')
            metrics['roc_auc_weighted'] = auc_weighted
        except ValueError as e:
            logger.warning(f"  ROC-AUC calculation error: {e}")
            metrics['roc_auc_macro'] = None
            metrics['roc_auc_weighted'] = None
    
    # Classification report
    report = classification_report(y_test, y_pred, target_names=LABEL_NAMES, 
                                   zero_division=0, output_dict=True)
    metrics['classification_report'] = report
    
    # Log summary
    logger.info(f"  {model_name} Results:")
    logger.info(f"    Accuracy:         {metrics['accuracy']:.4f}")
    logger.info(f"    Precision (macro): {metrics['precision_macro']:.4f}")
    logger.info(f"    Recall (macro):    {metrics['recall_macro']:.4f}")
    logger.info(f"    F1 (macro):        {metrics['f1_macro']:.4f}")
    if metrics.get('roc_auc_macro'):
        logger.info(f"    ROC-AUC (macro):   {metrics['roc_auc_macro']:.4f}")
    logger.info(f"    Confusion Matrix:")
    for i, row in enumerate(cm):
        logger.info(f"      {LABEL_NAMES[i]:>6}: {row}")
    
    return metrics

def compare_models(all_metrics: list) -> pd.DataFrame:
    """Build a comparison DataFrame across all evaluated models."""
    comparison_cols = [
        'model_name', 'accuracy',
        'precision_macro', 'recall_macro', 'f1_macro',
        'precision_weighted', 'recall_weighted', 'f1_weighted',
        'roc_auc_macro',
        'precision_Low', 'recall_Low', 'f1_Low',
        'precision_Medium', 'recall_Medium', 'f1_Medium',
        'precision_High', 'recall_High', 'f1_High',
    ]
    
    rows = []
    for m in all_metrics:
        row = {col: m.get(col) for col in comparison_cols}
        rows.append(row)
    
    comparison = pd.DataFrame(rows)
    
    # Round numeric columns
    numeric_cols = comparison.select_dtypes(include=[np.number]).columns
    comparison[numeric_cols] = comparison[numeric_cols].round(4)
    
    logger.info("\nModel Comparison Table:")
    logger.info(comparison.to_string(index=False))
    
    return comparison

def save_evaluation_results(all_metrics: list, comparison: pd.DataFrame, output_dir: str):
    """Save evaluation results to files."""
    os.makedirs(output_dir, exist_ok=True)
    
    # Save comparison table
    comparison.to_csv(os.path.join(output_dir, 'model_comparison.csv'), index=False)
    
    # Save detailed metrics as JSON
    # Convert numpy types for JSON serialization
    def convert_numpy(obj):
        if isinstance(obj, (np.integer,)):
            return int(obj)
        elif isinstance(obj, (np.floating,)):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        return obj
    
    for m in all_metrics:
        clean_metrics = {}
        for k, v in m.items():
            clean_metrics[k] = convert_numpy(v)
        
        filepath = os.path.join(output_dir, f"{m['model_name']}_metrics.json")
        with open(filepath, 'w') as f:
            json.dump(clean_metrics, f, indent=2, default=str)
    
    logger.info(f"  Evaluation results saved to {output_dir}")
