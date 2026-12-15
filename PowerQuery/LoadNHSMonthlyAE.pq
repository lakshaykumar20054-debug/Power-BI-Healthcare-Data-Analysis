// Load the official NHS England monthly A&E CSV downloaded from:
// https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/
// Save the CSV under your repository's data folder and replace the path below.
// The official workbook layout can change; inspect the header/data dictionary first.
let
    Source = Csv.Document(
        File.Contents("C:\\REPLACE\\WITH\\REPOSITORY\\data\\Monthly AE.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    TrimmedHeaders = Table.TransformColumnNames(Headers, each Text.Trim(_))
in
    TrimmedHeaders
