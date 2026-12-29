---
{"dg-publish":true,"permalink":"/notes/scatter-plot/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.059+05:30","updated":"2026-12-29T16:26:04.060+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["05.Measure of Data Distribution"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"]}}
---


> [!NOTE] Definition
> Plot of one type of data (variable) against the other. Best suited for finding relationship/correlation between two variables. 

$$
#import "@preview/cetz:0.5.2"
#import "@preview/cetz-plot:0.1.4": plot

#cetz.canvas(length: 1cm, {
  plot.plot(
    size: (12, 6),
    x-min: 0, x-max: 11, x-tick-step: 2,
    y-min: 0, y-max: 11, y-tick-step: 2,
    {
      plot.add(
        (
          (0, 0), (2, 2), (3, 0), (4, 4), (5, 7), 
          (6, 6), (7, 9), (8, 5), (9, 9), (10, 1)
        ),
        style: (stroke: none, fill: blue),
        mark: "o",
        mark-size: 0.2
      )
    }
  )
})


$$

The plot can indicate that the two variable be positively correlated if the trend line slopes positively. Negatively correlated if the trend line has a negative slope and no relationship if the points are truly scatter without it being possible to draw a trend line. 


# References
Derived From :: [[_Notes/Measure of Data Distribution\|Measure of Data Distribution]]
Related To :: [[_Notes/BoxPlot\|BoxPlot]] [[_Notes/Histogram\|Histogram]]
Leads To ::
Opposes ::