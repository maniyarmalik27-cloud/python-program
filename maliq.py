const express = require('express');
const app = express();
app.use(express.json());

let books = [
  { id: 1, title: "Harry Potter", author: "J.K. Rowling", available: true },
  { id: 2, title: "Wings of Fire", author: "APJ Abdul Kalam", available: true }
];

// 1. Get all books
app.get('/books', (req, res) => {
  res.json(books);
});

// 2. Get one book by id
app.get('/books/:id', (req, res) => {
  let book = books.find(b => b.id == req.params.id);
  if (book) res.json(book);
  else res.status(404).json({ message: "Book not found" });
});

// 3. Add new book
app.post('/books', (req, res) => {
  let newBook = { id: books.length + 1, ...req.body };
  books.push(newBook);
  res.status(201).json(newBook);
});

// 4. Update book
app.put('/books/:id', (req, res) => {
  let book = books.find(b => b.id == req.params.id);
  if (book) {
    Object.assign(book, req.body);
    res.json(book);
  } else {
    res.status(404).json({ message: "Book not found" });
  }
});

// 5. Delete book
app.delete('/books/:id', (req, res) => {
  books = books.filter(b => b.id != req.params.id);
  res.json({ message: "Book deleted successfully" });
});

app.listen(3000, () => console.log("Server running on port 3000"));