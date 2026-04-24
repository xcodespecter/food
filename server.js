const express = require('express');
const path = require('path');
const { meals, userGoals, healthyAlternatives } = require('./data');

const app = express();
const PORT = process.env.PORT || 3000;

// Serve static files from the 'public' directory
app.use(express.static(path.join(__dirname, 'public')));

// API endpoints
app.get('/api/goals', (req, res) => {
  res.json(userGoals);
});

app.get('/api/meals', (req, res) => {
  // Can filter by query params here if needed, but we'll do frontend filtering for this scope.
  res.json(meals);
});

app.get('/api/alternatives', (req, res) => {
  res.json(healthyAlternatives);
});

app.listen(PORT, () => {
  console.log(`Server is running on http://localhost:${PORT}`);
});
