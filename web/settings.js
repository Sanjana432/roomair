export default {
  "controls": [
    {
      "name": "mode",
      "label": "Sensor trace",
      "value": "decay",
      "options": [
        [
          "decay",
          "Vacant-room decay"
        ],
        [
          "stuck",
          "Constant signal"
        ],
        [
          "reentry",
          "Unmodeled source returns"
        ]
      ]
    },
    {
      "name": "train",
      "label": "Readings used for fit",
      "value": 7,
      "min": 4,
      "max": 9
    }
  ],
  "view": "wide",
  "chart": "columns",
  "download": "sensor-fit"
};
