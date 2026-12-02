const express = require('express');
const app = express();
app.use(express.json());
// Middleware
app.use((req, res, next) => {
    console.log(req.method, req.url);
    next();
});
let products = [
    { id: 1, name: 'Laptop', price: 75000 }
];
let nextId = 2;
// GET products
app.get('/products', (req, res) => {
    res.json(products);
});
// POST product with validation
app.post('/products', (req, res) => {
    const { name, price } = req.body;
    if (!name || name.trim() === '') {
        return res.status(400).json({ error: 'Name is required' });
    }
    if (price <= 0 || price == null) {
        return res.status(400).json({ error: 'Price must be greater than 0' });
    }
    const product = { id: nextId++, name, price };
    products.push(product);
    res.status(201).json(product);
});
app.listen(3000, () => {
    console.log('Server running on port 3000');
});
