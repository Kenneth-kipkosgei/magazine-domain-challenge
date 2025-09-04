import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'lib'))

from author import Author
from magazine import Magazine
from article import Article

class TestAuthor:
    '''Author in author.py'''

    def test_has_name(self):
        '''Author is initialized with a name'''
        author_1 = Author("Carry Bradshaw")
        author_2 = Author("Nathaniel Hawthorne")

        assert(author_1.name == "Carry Bradshaw")
        assert(author_2.name == "Nathaniel Hawthorne")

    def test_name_is_string(self):
        '''Author name is of type str'''
        author_1 = Author("Carry Bradshaw")
        author_2 = Author("Nathaniel Hawthorne")

        assert(isinstance(author_1.name, str))
        assert(isinstance(author_2.name, str))

    def test_name_setter(self):
        '''Author name is of type str and longer than 0 characters'''
        author_1 = Author("Carry Bradshaw")
        
        # Test that name cannot be changed
        with pytest.raises(Exception):
            author_1.name = "New Name"

    def test_has_many_articles(self):
        '''Author has many articles.'''
        author_1 = Author("Carry Bradshaw")
        author_2 = Author("Nathaniel Hawthorne")
        magazine_1 = Magazine("Vogue", "Fashion")
        magazine_2 = Magazine("AD", "Architecture")
        article_1 = Article(author_1, magazine_1, "How to wear a tutu with style")
        article_2 = Article(author_1, magazine_2, "Dating life in NYC")
        article_3 = Article(author_2, magazine_1, "2023 Eccentric Design Trends")

        assert(len(author_1.articles()) == 2)
        assert(len(author_2.articles()) == 1)
        assert(article_1 in author_1.articles())
        assert(article_2 in author_1.articles())
        assert(article_3 not in author_1.articles())
        assert(article_3 in author_2.articles())

    def test_articles_of_type_articles(self):
        '''Author articles are of type Article'''
        author_1 = Author("Carry Bradshaw")
        magazine_1 = Magazine("Vogue", "Fashion")
        Article(author_1, magazine_1, "How to wear a tutu with style")

        assert(isinstance(author_1.articles()[0], Article))

    def test_has_many_magazines(self):
        '''Author has many magazines.'''
        author_1 = Author("Carry Bradshaw")
        magazine_1 = Magazine("Vogue", "Fashion")
        magazine_2 = Magazine("AD", "Architecture")
        Article(author_1, magazine_1, "How to wear a tutu with style")
        Article(author_1, magazine_2, "Dating life in NYC")

        assert(len(author_1.magazines()) == 2)
        assert(magazine_1 in author_1.magazines())
        assert(magazine_2 in author_1.magazines())

    def test_magazines_of_type_magazine(self):
        '''Author magazines are of type Magazine'''
        author_1 = Author("Carry Bradshaw")
        magazine_1 = Magazine("Vogue", "Fashion")
        magazine_2 = Magazine("AD", "Architecture")
        Article(author_1, magazine_1, "How to wear a tutu with style")
        Article(author_1, magazine_2, "Dating life in NYC")

        assert(isinstance(author_1.magazines()[0], Magazine))
        assert(isinstance(author_1.magazines()[1], Magazine))

    def test_magazines_are_unique(self):
        '''Author magazines are unique.'''
        author_1 = Author("Carry Bradshaw")
        magazine_1 = Magazine("Vogue", "Fashion")
        Article(author_1, magazine_1, "How to wear a tutu with style")
        Article(author_1, magazine_1, "How to be single and happy")

        assert(len(set(author_1.magazines())) == len(author_1.magazines()))
        assert(len(author_1.magazines()) == 1)

    def test_add_article(self):
        '''Author can add an article'''
        author_1 = Author("Carry Bradshaw")
        magazine_1 = Magazine("Vogue", "Fashion")
        
        article = author_1.add_article(magazine_1, "Test Article Title")
        
        assert(isinstance(article, Article))
        assert(article.author == author_1)
        assert(article.magazine == magazine_1)
        assert(article.title == "Test Article Title")

    def test_topic_areas(self):
        '''Author returns list of topic areas'''
        author_1 = Author("Carry Bradshaw")
        magazine_1 = Magazine("Vogue", "Fashion")
        magazine_2 = Magazine("AD", "Architecture")
        Article(author_1, magazine_1, "How to wear a tutu with style")
        Article(author_1, magazine_2, "Dating life in NYC")
        
        topic_areas = author_1.topic_areas()
        assert(len(topic_areas) == 2)
        assert("Fashion" in topic_areas)
        assert("Architecture" in topic_areas)

    def test_topic_areas_are_unique(self):
        '''Author topic areas are unique'''
        author_1 = Author("Carry Bradshaw")
        magazine_1 = Magazine("Vogue", "Fashion")
        Article(author_1, magazine_1, "How to wear a tutu with style")
        Article(author_1, magazine_1, "How to be single and happy")
        
        topic_areas = author_1.topic_areas()
        assert(len(topic_areas) == 1)
        assert("Fashion" in topic_areas)