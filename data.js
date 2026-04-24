// data.js
const today = new Date().toISOString().split('T')[0]; // Format: YYYY-MM-DD

// Helper function to generate time
function getTime(hours, minutes) {
  const d = new Date();
  d.setHours(hours, minutes, 0, 0);
  return d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

// User daily goals
const userGoals = {
  calories: 2000,
  carbs: 250,
  protein: 120,
  fat: 60
};

// Healthy alternatives for suggestions
const healthyAlternatives = {
  "French Fries": { name: "Baked Sweet Potato Wedges", calories: 150, carbs: 35, protein: 2, fat: 1, healthScore: "A" },
  "Soda": { name: "Sparkling Water with Lemon", calories: 0, carbs: 0, protein: 0, fat: 0, healthScore: "A" },
  "Candy Bar": { name: "Dark Chocolate & Almonds", calories: 200, carbs: 15, protein: 5, fat: 14, healthScore: "B+" },
  "White Bread": { name: "Whole Grain Bread", calories: 100, carbs: 18, protein: 4, fat: 1, healthScore: "A-" },
  "Donut": { name: "Greek Yogurt with Berries", calories: 120, carbs: 15, protein: 12, fat: 2, healthScore: "A" },
  "Ice Cream": { name: "Frozen Yogurt", calories: 140, carbs: 25, protein: 4, fat: 2, healthScore: "B" }
};

const meals = [
  {
    id: "m1",
    mealType: "Breakfast",
    time: getTime(8, 0),
    items: [
      { name: "Oatmeal", portion: "1 cup", calories: 150, carbs: 27, protein: 5, fat: 2, healthScore: "A" },
      { name: "Blueberries", portion: "1/2 cup", calories: 42, carbs: 11, protein: 1, fat: 0, healthScore: "A" },
      { name: "Almond Milk", portion: "1 cup", calories: 30, carbs: 1, protein: 1, fat: 2.5, healthScore: "B+" },
      { name: "Scrambled Eggs", portion: "2 eggs", calories: 140, carbs: 1, protein: 12, fat: 10, healthScore: "B" }
    ]
  },
  {
    id: "m2",
    mealType: "Morning Snack",
    time: getTime(10, 30),
    items: [
      { name: "Apple", portion: "1 medium", calories: 95, carbs: 25, protein: 0.5, fat: 0.3, healthScore: "A" },
      { name: "Peanut Butter", portion: "1 tbsp", calories: 94, carbs: 3, protein: 4, fat: 8, healthScore: "B" }
    ]
  },
  {
    id: "m3",
    mealType: "Lunch",
    time: getTime(13, 0),
    items: [
      { name: "Grilled Chicken Breast", portion: "150g", calories: 248, carbs: 0, protein: 46, fat: 5, healthScore: "A" },
      { name: "Brown Rice", portion: "1 cup", calories: 216, carbs: 45, protein: 5, fat: 2, healthScore: "A-" },
      { name: "Steamed Broccoli", portion: "1 cup", calories: 55, carbs: 11, protein: 4, fat: 0.6, healthScore: "A" },
      { name: "Soda", portion: "1 can", calories: 150, carbs: 39, protein: 0, fat: 0, healthScore: "F" }
    ]
  },
  {
    id: "m4",
    mealType: "Afternoon Snack",
    time: getTime(16, 0),
    items: [
      { name: "Greek Yogurt", portion: "150g", calories: 100, carbs: 6, protein: 15, fat: 0, healthScore: "A" },
      { name: "Honey", portion: "1 tbsp", calories: 64, carbs: 17, protein: 0, fat: 0, healthScore: "C" },
      { name: "Walnuts", portion: "1 oz", calories: 185, carbs: 4, protein: 4, fat: 18, healthScore: "A-" }
    ]
  },
  {
    id: "m5",
    mealType: "Dinner",
    time: getTime(19, 30),
    items: [
      { name: "Baked Salmon", portion: "150g", calories: 309, carbs: 0, protein: 34, fat: 19, healthScore: "A+" },
      { name: "Quinoa", portion: "1/2 cup", calories: 111, carbs: 20, protein: 4, fat: 2, healthScore: "A" },
      { name: "Asparagus", portion: "1 cup", calories: 27, carbs: 5, protein: 3, fat: 0.2, healthScore: "A" },
      { name: "Ice Cream", portion: "1/2 cup", calories: 137, carbs: 16, protein: 2, fat: 7, healthScore: "D" }
    ]
  }
];

// Calculate totals for each meal
meals.forEach(meal => {
  meal.totalCalories = meal.items.reduce((sum, item) => sum + item.calories, 0);
  meal.totalCarbs = meal.items.reduce((sum, item) => sum + item.carbs, 0);
  meal.totalProtein = meal.items.reduce((sum, item) => sum + item.protein, 0);
  meal.totalFat = meal.items.reduce((sum, item) => sum + item.fat, 0);
  meal.date = today;
});

module.exports = {
  meals,
  userGoals,
  healthyAlternatives
};
