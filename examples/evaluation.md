# Evaluation Examples

## Normal Test Cases

| # | Input | Expected | Actual |
|---|-------|----------|--------|
| 1 | I love this phone, it works great! | Positive | (app chala kar likho) |
| 2 | This is the worst service ever. | Negative | (app chala kar likho) |
| 3 | The meeting is at 5 PM tomorrow. | Neutral | (app chala kar likho) |
| 4 | The food was okay, nothing special. | Neutral | (app chala kar likho) |
| 5 | Not bad at all, I actually enjoyed it. | Positive | (app chala kar likho) |

## Failure Cases

| # | Input | Expected Behavior | Actual |
|---|-------|-------------------|--------|
| 1 | (empty text) | Error: Text khali hai | (app chala kar likho) |
| 2 | Text longer than 2000 characters | Error: Text bohat lamba hai | (app chala kar likho) |
| 3 | Wrong or missing API key | Error: API key missing / API call fail | (app chala kar likho) |
| 4 | Sarcasm: "Oh great, another delay." | May be misclassified | (app chala kar likho) |

## Notes
- Errors are handled with try/except, so the app never crashes.
- Sarcasm is a known limitation of the model.
