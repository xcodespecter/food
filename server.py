import http.server
import socketserver
import json
import os
import urllib.parse

PORT = 3000
DIRECTORY = "public"

# Load data similar to data.js
today = "2026-04-24"

userGoals = {
  "calories": 2000,
  "carbs": 250,
  "protein": 120,
  "fat": 60
}

healthyAlternatives = {
  "French Fries": { "name": "Baked Sweet Potato Wedges", "calories": 150, "carbs": 35, "protein": 2, "fat": 1, "healthScore": "A" },
  "Soda": { "name": "Sparkling Water with Lemon", "calories": 0, "carbs": 0, "protein": 0, "fat": 0, "healthScore": "A" },
  "Candy Bar": { "name": "Dark Chocolate & Almonds", "calories": 200, "carbs": 15, "protein": 5, "fat": 14, "healthScore": "B+" },
  "White Bread": { "name": "Whole Grain Bread", "calories": 100, "carbs": 18, "protein": 4, "fat": 1, "healthScore": "A-" },
  "Donut": { "name": "Greek Yogurt with Berries", "calories": 120, "carbs": 15, "protein": 12, "fat": 2, "healthScore": "A" },
  "Ice Cream": { "name": "Frozen Yogurt", "calories": 140, "carbs": 25, "protein": 4, "fat": 2, "healthScore": "B" }
}

meals = [
  {
    "id": "m1",
    "mealType": "Breakfast",
    "time": "08:00 AM",
    "items": [
      { "name": "Oatmeal", "portion": "1 cup", "calories": 150, "carbs": 27, "protein": 5, "fat": 2, "healthScore": "A" },
      { "name": "Blueberries", "portion": "1/2 cup", "calories": 42, "carbs": 11, "protein": 1, "fat": 0, "healthScore": "A" },
      { "name": "Almond Milk", "portion": "1 cup", "calories": 30, "carbs": 1, "protein": 1, "fat": 2.5, "healthScore": "B+" },
      { "name": "Scrambled Eggs", "portion": "2 eggs", "calories": 140, "carbs": 1, "protein": 12, "fat": 10, "healthScore": "B" }
    ]
  },
  {
    "id": "m2",
    "mealType": "Morning Snack",
    "time": "10:30 AM",
    "items": [
      { "name": "Apple", "portion": "1 medium", "calories": 95, "carbs": 25, "protein": 0.5, "fat": 0.3, "healthScore": "A" },
      { "name": "Peanut Butter", "portion": "1 tbsp", "calories": 94, "carbs": 3, "protein": 4, "fat": 8, "healthScore": "B" }
    ]
  },
  {
    "id": "m3",
    "mealType": "Lunch",
    "time": "01:00 PM",
    "items": [
      { "name": "Grilled Chicken Breast", "portion": "150g", "calories": 248, "carbs": 0, "protein": 46, "fat": 5, "healthScore": "A" },
      { "name": "Brown Rice", "portion": "1 cup", "calories": 216, "carbs": 45, "protein": 5, "fat": 2, "healthScore": "A-" },
      { "name": "Steamed Broccoli", "portion": "1 cup", "calories": 55, "carbs": 11, "protein": 4, "fat": 0.6, "healthScore": "A" },
      { "name": "Soda", "portion": "1 can", "calories": 150, "carbs": 39, "protein": 0, "fat": 0, "healthScore": "F" }
    ]
  },
  {
    "id": "m4",
    "mealType": "Afternoon Snack",
    "time": "04:00 PM",
    "items": [
      { "name": "Greek Yogurt", "portion": "150g", "calories": 100, "carbs": 6, "protein": 15, "fat": 0, "healthScore": "A" },
      { "name": "Honey", "portion": "1 tbsp", "calories": 64, "carbs": 17, "protein": 0, "fat": 0, "healthScore": "C" },
      { "name": "Walnuts", "portion": "1 oz", "calories": 185, "carbs": 4, "protein": 4, "fat": 18, "healthScore": "A-" }
    ]
  },
  {
    "id": "m5",
    "mealType": "Dinner",
    "time": "07:30 PM",
    "items": [
      { "name": "Baked Salmon", "portion": "150g", "calories": 309, "carbs": 0, "protein": 34, "fat": 19, "healthScore": "A+" },
      { "name": "Quinoa", "portion": "1/2 cup", "calories": 111, "carbs": 20, "protein": 4, "fat": 2, "healthScore": "A" },
      { "name": "Asparagus", "portion": "1 cup", "calories": 27, "carbs": 5, "protein": 3, "fat": 0.2, "healthScore": "A" },
      { "name": "Ice Cream", "portion": "1/2 cup", "calories": 137, "carbs": 16, "protein": 2, "fat": 7, "healthScore": "D" }
    ]
  }
]

for meal in meals:
    meal["totalCalories"] = sum(item["calories"] for item in meal["items"])
    meal["totalCarbs"] = sum(item["carbs"] for item in meal["items"])
    meal["totalProtein"] = sum(item["protein"] for item in meal["items"])
    meal["totalFat"] = sum(item["fat"] for item in meal["items"])
    meal["date"] = today


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        if parsed_path.path == '/api/goals':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(userGoals).encode('utf-8'))
        elif parsed_path.path == '/api/meals':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(meals).encode('utf-8'))
        elif parsed_path.path == '/api/alternatives':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(healthyAlternatives).encode('utf-8'))
        else:
            super().do_GET()

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print("Serving at port", PORT)
    httpd.serve_forever()
