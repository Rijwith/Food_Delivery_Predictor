# Dispatch · Food delivery predictor

[Open the interactive demo](https://rijwith-delivery.onrender.com) · No account required

Compare morning, lunch and evening orders. Change traffic or pickup time to recalculate the arrival and compare four traffic conditions side by side.

![Desktop preview](preview.jpg)

## Run locally

From the repository root, run `python -m http.server 8000 --directory site` and open http://localhost:8000.

## Inference

The browser evaluates the original linear regression using 38 numeric and one-hot features and the intercept from model.pkl. No executable pickle is loaded at runtime. The coordinates also drive a separate great-circle distance calculation. The route graphic is illustrative.

The result is a scenario estimate from order time. There is no live traffic, road routing or location lookup. Predictions no longer than the pickup delay are flagged as outside the useful range. Holdout accuracy is unavailable.

## Verification

Run `pip install -r requirements.txt` and `python -m unittest test_predictor` to verify the Flask page and exported coefficient parity. Run `python main.py` to serve via Flask.

Built by Rijwith Mamidi.
