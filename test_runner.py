#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'lib'))

from author import Author
from magazine import Magazine
from article import Article

def test_all():
    # Clear any existing data
    Article.all = []
    Magazine.all = []
    
    print("Running comprehensive tests...")
    
    # Test 1: Basic instantiation
    author1 = Author("John Doe")
    author2 = Author("Jane Smith")
    magazine1 = Magazine("Tech Today", "Technology")
    magazine2 = Magazine("Science Weekly", "Science")
    
    assert author1.name == "John Doe"
    assert magazine1.name == "Tech Today"
    assert magazine1.category == "Technology"
    print("✓ Basic instantiation works")
    
    # Test 2: Article creation and relationships
    article1 = Article(author1, magazine1, "The Future of AI Technology")
    article2 = Article(author1, magazine2, "Climate Change Solutions")
    article3 = Article(author2, magazine1, "Programming Best Practices")
    
    assert len(author1.articles()) == 2
    assert len(magazine1.articles()) == 2
    assert article1.author == author1
    assert article1.magazine == magazine1
    print("✓ Article relationships work")
    
    # Test 3: Many-to-many relationships
    assert len(author1.magazines()) == 2
    assert magazine1 in author1.magazines()
    assert magazine2 in author1.magazines()
    
    assert len(magazine1.contributors()) == 2
    assert author1 in magazine1.contributors()
    assert author2 in magazine1.contributors()
    print("✓ Many-to-many relationships work")
    
    # Test 4: Aggregate methods
    assert len(author1.topic_areas()) == 2
    assert "Technology" in author1.topic_areas()
    assert "Science" in author1.topic_areas()
    
    titles = magazine1.article_titles()
    assert len(titles) == 2
    assert "The Future of AI Technology" in titles
    print("✓ Aggregate methods work")
    
    # Test 5: Add article method
    new_article = author1.add_article(magazine1, "New Test Article")
    assert isinstance(new_article, Article)
    assert new_article.author == author1
    assert new_article.magazine == magazine1
    assert len(author1.articles()) == 3
    print("✓ Add article method works")
    
    # Test 6: Contributing authors (>2 articles)
    # Add more articles for author1 to magazine1
    author1.add_article(magazine1, "Another Test Article")
    author1.add_article(magazine1, "Yet Another Article")
    
    contributing = magazine1.contributing_authors()
    assert contributing is not None
    assert author1 in contributing
    print("✓ Contributing authors method works")
    
    # Test 7: Top publisher
    top = Magazine.top_publisher()
    assert top == magazine1  # Should have the most articles
    print("✓ Top publisher method works")
    
    # Test 8: Edge cases
    author_no_articles = Author("No Articles Author")
    assert author_no_articles.topic_areas() is None
    
    empty_magazine = Magazine("Empty Mag", "Empty")
    assert empty_magazine.article_titles() is None
    assert empty_magazine.contributing_authors() is None
    print("✓ Edge cases handled correctly")
    
    print("\n🎉 All tests passed! Implementation is complete and working.")

if __name__ == "__main__":
    test_all()