
/* This project demonstrates a basic relational database structure using PostgreSQL. It includes table creation with Primary and Foreign Keys, and data manipulation using SQL JOINS. */

--  Create Authors Table
CREATE TABLE Authors (
    author_id SERIAL PRIMARY KEY, -- Unique ID for each author
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    country VARCHAR(50)
);

-- 2. Create Books Table
CREATE TABLE Books (
    book_id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    genre VARCHAR(30), -- Genre means 'Tür' (e.g. Sci-Fi, History)
    price DECIMAL(10, 2),
    published_date DATE,
    author_id INT,
    -- Establishing a relationship (Foreign Key)
    CONSTRAINT fk_author 
        FOREIGN KEY(author_id) 
        REFERENCES Authors(author_id)
);

-- Inserting authors
INSERT INTO Authors (first_name, last_name, country)
VALUES 
('Stephen', 'King', 'USA'),
('J.K.', 'Rowling', 'UK'),
('Sabahattin', 'Ali', 'Turkey');

-- Inserting books (linked to authors via IDs)
INSERT INTO Books (title, genre, price, published_date, author_id)
VALUES 
('The Shining', 'Horror', 15.99, '1977-01-28', 1),
('Harry Potter', 'Fantasy', 20.00, '1997-06-26', 2),
('Kürk Mantolu Madonna', 'Drama', 12.50, '1943-01-01', 3);

-- Let's see all books with their author names
SELECT 
    b.title AS "Book Title", 
    a.first_name || ' ' || a.last_name AS "Author Name",
    b.price AS "Price"
FROM Books b
JOIN Authors a ON b.author_id = a.author_id;

