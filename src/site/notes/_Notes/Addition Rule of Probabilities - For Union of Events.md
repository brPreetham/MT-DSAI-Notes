---
{"dg-publish":true,"permalink":"/notes/addition-rule-of-probabilities-for-union-of-events/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.274+05:30","updated":"2026-12-29T16:26:03.275+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["07.Introduction to Probability"],"SubModule":["04.02.01"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Addition Rule"]}}
---

# Abstract

> [!NOTE] Additive Rule of Probabilities - For Union of Events
> Additive rule tells us how to calculate probabilities for a compound event involving occurrence of either of events.


---
# Breakdown

Additive rule applies when the compound event can be expressed as united outcomes of two or more simplified events.

## General Case

Governs the  probabilities of events either of which can happen .

$$
P(A union B) = P(A) + P(B) - P(A inter B)
$$

Probability of either of the event happening is the sum of individual probabilities less the probability of both events a happening together.

<div class="excalidraw-svg"><svg version="1.1" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 461.0196533203125 342.7471923828125" width="461.0196533203125" height="342.7471923828125" class="excalidraw-svg" style="max-width: 100%; height: auto;"><!-- svg-source:excalidraw --><metadata/><defs><style class="style-fonts">      @font-face { font-family: Excalifont; src: url(data:font/woff2;base64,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); }</style></defs><rect x="0" y="0" width="461.0196533203125" height="342.7471923828125" fill="#ffffff"/><g stroke-linecap="round" transform="translate(12.44964599609375 10) rotate(0 211.9685974121094 133.64431762695312)"><path d="M32 0 C160.85 1.33, 289.04 2.21, 391.94 0 M32 0 C163.8 0.67, 295.55 1.5, 391.94 0 M391.94 0 C415.11 0.42, 425.54 11.77, 423.94 32 M391.94 0 C413.41 -0.75, 423.41 10.07, 423.94 32 M423.94 32 C422.73 104.92, 424.41 173.2, 423.94 235.29 M423.94 32 C424.37 102.22, 423.52 171.41, 423.94 235.29 M423.94 235.29 C424.02 256.67, 412.92 269, 391.94 267.29 M423.94 235.29 C422.41 256.29, 413.64 268.88, 391.94 267.29 M391.94 267.29 C305.42 267.23, 221.85 267.04, 32 267.29 M391.94 267.29 C307.05 267.8, 222.28 266.87, 32 267.29 M32 267.29 C11.23 265.67, -1.18 257.23, 0 235.29 M32 267.29 C10.96 266.09, 1.19 256.35, 0 235.29 M0 235.29 C0.7 172.9, 0.91 108.48, 0 32 M0 235.29 C0.74 160.32, 0.98 84.54, 0 32 M0 32 C0.22 12.61, 11.75 -0.66, 32 0 M0 32 C-0.18 12.54, 12.58 -2.11, 32 0" stroke="#1e1e1e" stroke-width="2" fill="none"/></g><g stroke-linecap="round" transform="translate(198.67529296875 68.05859375) rotate(0 78.3243408203125 78.32432556152344)"><path d="M98.34 2.36 C108.36 3.86, 118.99 11.31, 127.16 18.16 C135.33 25, 142.38 34.21, 147.35 43.43 C152.31 52.65, 156.24 62.88, 156.95 73.48 C157.65 84.07, 155.63 97.07, 151.6 107.02 C147.57 116.96, 140.43 125.6, 132.77 133.16 C125.11 140.72, 115.34 148.36, 105.62 152.37 C95.91 156.39, 85.08 158.14, 74.47 157.27 C63.86 156.4, 51.35 152, 41.95 147.15 C32.55 142.3, 24.51 136.18, 18.07 128.16 C11.63 120.14, 6.01 109.32, 3.29 99.03 C0.56 88.75, 0.14 76.92, 1.71 66.46 C3.29 55.99, 6.86 45.27, 12.71 36.24 C18.57 27.21, 27.93 18.04, 36.83 12.29 C45.74 6.55, 54.47 2.99, 66.15 1.76 C77.83 0.54, 99.18 3.5, 106.93 4.94 C114.68 6.39, 113 9.24, 112.65 10.44 M81.21 -0.66 C91.39 -1.7, 103.17 2.22, 112.8 6.91 C122.43 11.59, 132.11 19.11, 138.98 27.45 C145.85 35.78, 151.4 46.66, 154.02 56.92 C156.65 67.17, 156.42 78.66, 154.74 89 C153.05 99.34, 148.96 110.19, 143.9 118.95 C138.84 127.71, 132.9 135.54, 124.39 141.56 C115.87 147.59, 103.56 152.7, 92.81 155.11 C82.05 157.52, 70.09 158.67, 59.86 156.03 C49.63 153.4, 39.64 145.91, 31.44 139.31 C23.24 132.72, 15.9 125.5, 10.65 116.47 C5.39 107.45, 1.12 95.83, -0.09 85.14 C-1.3 74.46, -0.07 62.44, 3.37 52.34 C6.81 42.23, 13.36 32.13, 20.56 24.51 C27.77 16.88, 36.92 10.47, 46.58 6.58 C56.25 2.69, 73.2 1.91, 78.56 1.14 C83.92 0.37, 78.62 0.99, 78.74 1.96" stroke="none" stroke-width="0" fill="#a5d8ff"/><path d="M68.84 -0.36 C78.63 -2.7, 90.42 -0.19, 100.41 3.17 C110.41 6.52, 120.77 12.89, 128.82 19.75 C136.88 26.62, 144.23 34.87, 148.73 44.34 C153.23 53.82, 155.37 65.71, 155.81 76.61 C156.26 87.51, 155.25 99.94, 151.38 109.74 C147.51 119.53, 140.45 128.24, 132.59 135.38 C124.74 142.51, 114.3 149.04, 104.25 152.58 C94.19 156.11, 82.83 157.46, 72.25 156.61 C61.67 155.75, 50.26 152.57, 40.76 147.46 C31.26 142.34, 21.79 134.61, 15.25 125.93 C8.72 117.26, 3.91 105.87, 1.56 95.41 C-0.8 84.94, -1.05 73.47, 1.13 63.15 C3.31 52.82, 8.51 42.2, 14.65 33.46 C20.8 24.72, 28.32 16.28, 38 10.7 C47.68 5.13, 66.39 1.66, 72.74 -0.01 C79.1 -1.67, 75.96 -0.66, 76.12 0.69 M63.76 1.56 C73.29 -1.44, 84.71 1.22, 94.94 3.36 C105.17 5.49, 116.3 8.17, 125.15 14.39 C134 20.6, 142.83 31.3, 148.04 40.65 C153.25 50.01, 155.77 60.22, 156.41 70.52 C157.05 80.83, 155.26 92.39, 151.88 102.48 C148.5 112.57, 143.47 123.01, 136.12 131.06 C128.77 139.11, 117.63 146.46, 107.78 150.79 C97.92 155.12, 87.19 157.24, 76.97 157.05 C66.76 156.86, 56.02 154.15, 46.5 149.63 C36.97 145.1, 27.04 138.06, 19.83 129.89 C12.63 121.72, 6.23 110.86, 3.25 100.59 C0.28 90.32, 0.74 78.47, 2 68.27 C3.26 58.07, 5.84 48.54, 10.83 39.4 C15.82 30.26, 23.2 19.52, 31.93 13.42 C40.67 7.33, 57.92 4.49, 63.23 2.84 C68.54 1.18, 63.58 2.37, 63.78 3.49" stroke="#1971c2" stroke-width="2" fill="none"/></g><g stroke-opacity="0.6" fill-opacity="0.6" stroke-linecap="round" transform="translate(70.508056640625 69.154052734375) rotate(0 85.4447021484375 75.58570861816406)"><path d="M72 0.44 C82.74 -2.26, 96.07 -0.47, 107.34 2.35 C118.61 5.17, 130.78 10.88, 139.64 17.36 C148.49 23.84, 155.33 32.39, 160.48 41.23 C165.63 50.07, 169.58 60.14, 170.55 70.41 C171.52 80.69, 170.35 93.12, 166.29 102.85 C162.23 112.59, 154.47 121.66, 146.2 128.85 C137.93 136.04, 127.46 142.13, 116.66 145.98 C105.86 149.84, 93.08 152.44, 81.39 151.95 C69.7 151.46, 56.82 147.64, 46.52 143.02 C36.22 138.41, 26.92 132.22, 19.58 124.25 C12.23 116.28, 5.62 105.34, 2.44 95.19 C-0.74 85.04, -1.46 73.33, 0.51 63.35 C2.47 53.37, 7.81 43.89, 14.23 35.31 C20.65 26.73, 27.95 17.71, 39.03 11.84 C50.1 5.97, 72.25 1.64, 80.66 0.09 C89.06 -1.46, 89.38 1.37, 89.46 2.54 M97.8 0.93 C108.96 1.42, 120.23 6.83, 129.95 12.27 C139.67 17.71, 149.71 25.16, 156.11 33.56 C162.51 41.95, 166.44 52.35, 168.37 62.65 C170.3 72.95, 170.37 85.23, 167.69 95.36 C165.01 105.48, 159.14 115.74, 152.29 123.38 C145.45 131.02, 136.69 136.77, 126.63 141.19 C116.57 145.62, 103.47 149.13, 91.92 149.92 C80.36 150.71, 68.14 149.24, 57.31 145.94 C46.48 142.64, 35.18 136.99, 26.91 130.12 C18.64 123.25, 12.23 114.25, 7.68 104.71 C3.12 95.16, -0.81 82.99, -0.44 72.82 C-0.08 62.65, 4.94 53.05, 9.87 43.69 C14.81 34.34, 20.57 23.73, 29.15 16.7 C37.73 9.67, 49.95 4.41, 61.36 1.5 C72.76 -1.41, 91.42 -0.82, 97.58 -0.74 C103.74 -0.66, 98.49 0.59, 98.33 1.97" stroke="none" stroke-width="0" fill="#ffec99"/><path d="M124.75 8.33 C134.99 11.69, 143.83 19.12, 150.89 26.97 C157.95 34.82, 163.98 45.42, 167.12 55.43 C170.25 65.44, 171.41 76.77, 169.71 87.05 C168.02 97.32, 163.04 108.31, 156.93 117.06 C150.82 125.81, 142.87 134.01, 133.04 139.57 C123.22 145.13, 109.73 149.04, 97.97 150.4 C86.22 151.77, 73.62 150.4, 62.53 147.78 C51.44 145.15, 40.14 140.83, 31.42 134.64 C22.7 128.45, 15.39 119.8, 10.21 110.64 C5.03 101.47, 0.96 89.91, 0.34 79.65 C-0.28 69.39, 2.5 58.54, 6.48 49.1 C10.47 39.66, 16.28 30.35, 24.27 23.03 C32.26 15.71, 43.58 8.99, 54.43 5.17 C65.29 1.36, 77.02 -0.84, 89.4 0.16 C101.78 1.17, 121.64 9.05, 128.7 11.21 C135.75 13.38, 132.36 12.19, 131.71 13.14 M89.03 -0.37 C100.27 -0.81, 114.36 3.77, 124.71 8.79 C135.06 13.81, 143.74 21.6, 151.13 29.74 C158.52 37.89, 165.9 47.85, 169.04 57.65 C172.18 67.45, 171.86 78.63, 169.95 88.53 C168.05 98.43, 163.76 108.39, 157.6 117.06 C151.43 125.73, 143.07 134.92, 132.96 140.55 C122.85 146.17, 108.84 149.26, 96.94 150.8 C85.03 152.34, 72.54 152.42, 61.53 149.77 C50.52 147.11, 39.6 141.84, 30.87 134.88 C22.15 127.93, 14.36 117.5, 9.19 108.02 C4.01 98.55, 0.58 88.04, -0.19 78.05 C-0.96 68.06, 0.12 57.65, 4.55 48.08 C8.98 38.51, 18.04 27.7, 26.42 20.6 C34.79 13.51, 44.19 8.72, 54.78 5.52 C65.38 2.31, 83.81 1.79, 89.98 1.37 C96.16 0.96, 91.79 1.77, 91.84 3.02" stroke="#1e1e1e" stroke-width="2" fill="none"/></g><g transform="translate(152.212646484375 17.688629150390625) rotate(0 63.359947204589844 12.5)"><text x="0" y="17.619999999999997" font-family="Excalifont, Xiaolai, sans-serif, Segoe UI Emoji" font-size="20px" fill="#1e1e1e" text-anchor="start" style="white-space: pre;" direction="ltr" dominant-baseline="alphabetic">Sample Space</text></g><g transform="translate(129.8851318359375 98.77536010742188) rotate(0 6.7599945068359375 12.5)"><text x="0" y="17.619999999999997" font-family="Excalifont, Xiaolai, sans-serif, Segoe UI Emoji" font-size="20px" fill="#1e1e1e" text-anchor="start" style="white-space: pre;" direction="ltr" dominant-baseline="alphabetic">A</text></g><g transform="translate(290.8851318359375 87.77536010742188) rotate(0 7.609992980957031 12.5)"><text x="0" y="17.619999999999997" font-family="Excalifont, Xiaolai, sans-serif, Segoe UI Emoji" font-size="20px" fill="#1e1e1e" text-anchor="start" style="white-space: pre;" direction="ltr" dominant-baseline="alphabetic">B</text></g><g stroke-linecap="round"><g stroke-opacity="0.3" fill-opacity="0.3" transform="translate(218.3931884765625 143.64431762695312) rotate(0 41.541555595397945 54.00036640167235)"><path d="M0.83 -0.99 C14.36 16.98, 68.62 90.68, 82.25 109" stroke="#1e1e1e" stroke-width="2.5" fill="none" stroke-dasharray="1.5 8"/></g></g><mask/><g transform="translate(304.5662841796875 241.43045043945312) rotate(0 29.54998016357422 12.5)"><text x="0" y="17.619999999999997" font-family="Excalifont, Xiaolai, sans-serif, Segoe UI Emoji" font-size="20px" fill="#1e1e1e" text-anchor="start" style="white-space: pre;" direction="ltr" dominant-baseline="alphabetic">A &amp; B</text></g><g transform="translate(10 282.7471923828125) rotate(0 220.50982666015625 25)"><text x="0" y="17.619999999999997" font-family="Excalifont, Xiaolai, sans-serif, Segoe UI Emoji" font-size="20px" fill="#1e1e1e" text-anchor="start" style="white-space: pre;" direction="ltr" dominant-baseline="alphabetic">(A &amp; B) gets included twice when adding</text><text x="0" y="42.62" font-family="Excalifont, Xiaolai, sans-serif, Segoe UI Emoji" font-size="20px" fill="#1e1e1e" text-anchor="start" style="white-space: pre;" direction="ltr" dominant-baseline="alphabetic">and hence must be subtracted after addition</text></g></svg></div>

### [[_Notes/Mutually Exclusive Events in Probability\|Mutually Exclusive Events]] Subcase.

In case of mutually exclusive event there is not common outcomes thus P(A $inter$ B ) is 0 and hence the formula becomes

$$
P(A union  B) = P(A) + P(B) \ forall "Mutually exclusive event A and B"
$$



---
# Case Studies

## Union of  events.

> [!example] Examples
> Compound event C: A die roll results in either an Even Number or Number less than 2
> To simplify the probability calculation we express it as an union of two  separate events.
> A : Roll results in Even number
> B : Roll results in a number < 3
> 
> C = A U B
> 

## Addition Rule - General Case. 

> [!example] Addition Rule - General case. 
> 
> A = Selecting king in a deck at Random 
> B = Selecting diamond suite  from a deck at random
>
>Events are not mutually exclusive. Diamond can be King.
>
> P(A) = 4/52 = 1/13
> P(B) = 13/52 = 1/4
> P(A $inter$ B) =  1/52  Only 1 card which both king and diamond
> 
> P( A $union$ B) = P(A) + P(B) - P(A $inter$ B)
>     = 1/13 + 1/4 -1/52
> 	= 4/13
> 


## Addition Rule - Mutually exclusive

> [!example] Addition Rule - General case. 
> 
> A = Selecting king in a deck at Random 
> B = Selecting Queen in a deck at Random 
>
>Events are  mutually exclusive. Queen can't be King.
>
> P(A) = 4/52 = 1/13
> P(B) = 4/52 = 1/13
> P(A $inter$ B) =  0  -- Mutually exclusive
> 
> P( A $union$ B) = P(A) + P(B) 
>     = 1/13 + 1/13
> 	= 2/13
> 



---
# Diverse




----
# References
Derived From ::  [[_Notes/Probability Rules for Compound Events\|Probability Rules for Compound Events]]
Related To ::  [[_Notes/Multiplication Rule of Probabilities - For Joint Events\|Multiplication Rule]]
Leads To ::  
Opposes ::  