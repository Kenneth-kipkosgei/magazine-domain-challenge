# Magazine Domain Code Challenge

**Author:** kennethkipkosgei

This project implements a Magazine domain with three models: Author, Article, and Magazine.

## Domain Relationships

- An Author has many Articles
- A Magazine has many Articles  
- Articles belong to both Author and Magazine
- Author - Magazine is a many-to-many relationship

## Models

### Author
- `__init__(name)` - Initialize with name (string, non-empty, immutable)
- `name` - Property returning author's name
- `articles()` - Returns list of all articles by this author
- `magazines()` - Returns unique list of magazines author has contributed to
- `add_article(magazine, title)` - Creates new article for this author
- `topic_areas()` - Returns unique list of magazine categories author has written for

### Magazine
- `__init__(name, category)` - Initialize with name (2-16 chars) and category (non-empty)
- `name` - Property for magazine name (mutable)
- `category` - Property for magazine category (mutable)
- `articles()` - Returns list of all articles in this magazine
- `contributors()` - Returns unique list of authors who have written for this magazine
- `article_titles()` - Returns list of article titles in this magazine
- `contributing_authors()` - Returns authors with more than 2 articles in this magazine
- `top_publisher()` - Class method returning magazine with most articles

### Article
- `__init__(author, magazine, title)` - Initialize with Author, Magazine, and title (5-50 chars, immutable)
- `title` - Property returning article title
- `author` - Property for article's author (mutable)
- `magazine` - Property for article's magazine (mutable)

## Usage

```python
from lib.author import Author
from lib.magazine import Magazine
from lib.article import Article

# Create instances
author = Author("John Doe")
magazine = Magazine("Tech Today", "Technology")
article = Article(author, magazine, "The Future of AI")

# Use relationships
print(author.articles())  # [article]
print(magazine.contributors())  # [author]
print(author.magazines())  # [magazine]
```

## Testing

Run the test suite:
```bash
python3 test_runner.py
```

## Debug Console

Use the debug console for interactive testing:
```bash
cd lib
python3 debug.py
```