// Readable labels for the model's feature names.
// The model itself still uses the raw names (e.g. lag1_accident_rate);
// this file only changes how they are shown on screen.
//
// Naming scheme used in ml/features/temporal_features.py:
//   lag1_X           -> value of X in the last data year (one year before the forecast year)
//   lag2_X           -> value of X two years before the forecast year
//   rolling3_mean_X  -> average of X over the 3 years before the forecast year
//   rolling3_max_X   -> highest value of X over the 3 years before the forecast year
//   *_trend/*_change -> lag1 value minus lag2 value (year-on-year change)
//   The model uses NO values from the forecast year itself.

const BASE_LABELS = {
  total_employee_hours: 'Employee hours',
  total_employees: 'Number of employees',
  coal_production: 'Coal production',
  total_inspections: 'Inspections',
  inspection_hours: 'Inspection hours',
  total_violations: 'Violations',
  ss_violations: 'Serious (S&S) violations',
  total_penalties: 'Penalties',
  methane_liberation: 'Methane released',
  total_accidents: 'Accidents',
  fatalities: 'Fatalities',
  serious_injuries: 'Serious injuries',
  days_lost: 'Work days lost',
  days_restricted: 'Restricted-duty days',
  accident_rate: 'Accident rate',
  fatality_rate: 'Fatality rate',
  violation_rate: 'Violation rate',
  ss_violation_rate: 'Serious (S&S) violation rate',
  inspection_rate: 'Inspection rate',
  severity_rate: 'Days lost per accident',
  hazard_electrical: 'Electrical accidents',
  hazard_explosion_gas_fire: 'Explosion / gas / fire accidents',
  hazard_ground_roof_failure: 'Roof / ground fall accidents',
  hazard_handling_materials: 'Material handling accidents',
  hazard_handtools: 'Hand tool accidents',
  hazard_machinery_transport: 'Machinery / transport accidents',
  hazard_other: 'Other accidents',
  hazard_slip_fall: 'Slip / fall accidents',
  hazard_water_flooding: 'Flooding accidents',
};

const SPECIAL_LABELS = {
  accident_trend: 'Change in accidents (year-on-year)',
  accident_trend_pct: 'Change in accidents (%, year-on-year)',
  accident_rate_trend: 'Change in accident rate (year-on-year)',
  accident_rate_trend_pct: 'Change in accident rate (%, year-on-year)',
  hours_change: 'Change in employee hours (year-on-year)',
  hours_change_pct: 'Change in employee hours (%, year-on-year)',
  employee_change: 'Change in employees (year-on-year)',
  employee_change_pct: 'Change in employees (%, year-on-year)',
  violation_trend: 'Change in violations (year-on-year)',
  violation_trend_pct: 'Change in violations (%, year-on-year)',
  inspection_trend: 'Change in inspections (year-on-year)',
  inspection_trend_pct: 'Change in inspections (%, year-on-year)',
  production_change: 'Change in coal production (year-on-year)',
  production_change_pct: 'Change in coal production (%, year-on-year)',
  accident_increasing: 'Accidents were rising',
  violation_increasing: 'Violations were rising',
  has_lag2: 'Two prior years of history available',
};

const base = (name) => BASE_LABELS[name] || name.replace(/_/g, ' ');

export function featureLabel(raw) {
  if (!raw) return '';
  if (SPECIAL_LABELS[raw]) return SPECIAL_LABELS[raw];

  let m;
  if ((m = raw.match(/^lag1_(.+)$/))) return `${base(m[1])} (last year)`;
  if ((m = raw.match(/^lag2_(.+)$/))) return `${base(m[1])} (2 years ago)`;
  if ((m = raw.match(/^rolling3_mean_(.+)$/))) return `${base(m[1])} (3-year average)`;
  if ((m = raw.match(/^rolling3_max_(.+)$/))) return `${base(m[1])} (3-year peak)`;
  if ((m = raw.match(/^current_mine_type_(.+)$/))) return `Current mine type: ${m[1]}`;
  if ((m = raw.match(/^mine_type_(.+)$/))) return `Mine type: ${m[1]}`;
  if (BASE_LABELS[raw]) return `${BASE_LABELS[raw]} (current year)`;

  return raw.replace(/_/g, ' ');
}
