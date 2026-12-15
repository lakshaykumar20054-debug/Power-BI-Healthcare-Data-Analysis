// DEPRECATED DEMO QUERY.
// This legacy query reads healthcare_visits.csv, which is synthetic practice data.
// For genuine NHS A&E analysis, download the official monthly CSV/XLS and use
// PowerQuery/LoadNHSMonthlyAE.pq after editing its local file path.
let
    Source = "Use LoadNHSMonthlyAE.pq for official NHS England data"
in
    Source
