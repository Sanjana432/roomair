# RoomAir

RoomAir tests whether a synthetic carbon-dioxide sensor trace supports a single-zone exponential decay model. It fits early readings and compares the resulting predictions with readings withheld from the fit.

~~~sh
python -m unittest -v
python app.py
~~~

Open http://127.0.0.1:8107. Compare a vacant-room trace with a constant sensor and with a fresh source that enters the room after training. The source changes prediction error without changing the fitted exchange rate when it appears only in the holdout.

Under the fixture's constant reference, well-mixed assumption, and zero internal source, log concentration excess is linear in elapsed minutes. The negative slope multiplied by 60 is the model's hourly exchange parameter. The report compares held-out root mean square error in ppm with a constant predictor. A non-decaying trend yields no estimate. Tests also check an independently generated exact curve and the absence of evaluation leakage.

The data are simulated and the model is designed for experiment interpretation. Real buildings can have variable outdoor concentration, mixed zones, drifting sensors, and unobserved sources. The app does not assess indoor health or certify a ventilation system.
