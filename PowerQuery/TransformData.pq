// Power Query M — Power-BI-Healthcare-Data-Analysis
// In Power BI Desktop: Home > New Source > Blank Query > Advanced Editor.
// Paste this script. It reads the public sample CSV from this repository.
// Refresh requires an internet connection and a public repository.

let
    Source = Csv.Document(
        Web.Contents("https://raw.githubusercontent.com/lakshaykumar20054-debug/Power-BI-Healthcare-Data-Analysis/main/healthcare_visits.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    TrimmedText = Table.TransformColumns(PromotedHeaders, {
        {"Gender", Text.Trim, type text}, {"Department", Text.Trim, type text},
        {"Visit_Type", Text.Trim, type text}, {"Outcome", Text.Trim, type text}
    }),
    TypedColumns = Table.TransformColumnTypes(TrimmedText, {
        {"Visit_ID", type text}, {"Visit_Date", type date}, {"Patient_Age", Int64.Type},
        {"Length_Of_Stay_Days", Int64.Type}, {"Bill_Amount", Currency.Type}
    }),
    CleanRows = Table.SelectRows(TypedColumns, each [Visit_ID] <> null and [Visit_ID] <> "")
in
    CleanRows
