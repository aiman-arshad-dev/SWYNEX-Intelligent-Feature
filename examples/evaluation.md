## Normal Test Cases

| # | Input | Expected | Actual |
|---|-------|----------|--------|
| 1 | I love this phone, it works great! | Positive | Positive |
| 2 | This is the worst service ever. | Negative | Negative |
| 3 | The meeting is at 5 PM tomorrow. | Neutral | Neutral |
| 4 | The food was okay, nothing special. | Neutral | Neutral |
| 5 | Not bad at all, I actually enjoyed it. | Positive | Positive |

## Failure Cases

| # | Input | Expected Behavior | Actual |
|---|-------|-------------------|--------|
| 1 | Empty text | Error: Text khali hai | Error: Text khali hai |
| 2 | Text longer than 2000 characters | Error: Text bohat lamba hai | Not Tested |
| 3 | Wrong or missing API key | Error: API key missing / API call fail | Not Tested |
| 4 | Oh great, another delay. (Sarcasm) | May be misclassified | Not Tested |

## Notes

- Empty text validation is working.
- The 2000-character limit test has not been performed.
- API key failure test has not been performed.
- Sarcasm is a known limitation of sentiment analysis.
- Errors are handled using try/except.
- Actual results are recorded based on tests performed.
