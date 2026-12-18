# standalone-datasheet-dashboard

A dashboard for the branch **negative parameters** datasheet: 17 branches, 8 liability parameters and 4 asset parameters, plus each branch's GAP NO.

`negative_parameters_dashboard.html` is the whole dashboard in one file, with the data inside it. No database, server or internet connection is needed: open it in any modern browser.

- Summary cards, GAP NO by branch, gaps per parameter, total shortfall per parameter
- Detail view for one branch
- Heatmap table that you can sort, filter, download as CSV and print

A value of zero or below counts as a gap, as it does in the source sheet.

To update the figures, edit the `RAW` list near the bottom of the file.
