import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_rating()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()


class TestBooksCollector:
# 1.Проверка добавления новой книги
    def test_add_new_book_adds_book(self, collector):
        collector.add_new_book('Гарри Поттер')

        assert 'Гарри Поттер' in collector.books_genre


# 2.Нельзя добавить одну и ту же книгу дважды
    def test_add_new_book_does_not_add_duplicate(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_new_book('Гарри Поттер')

        assert len(collector.books_genre) == 1


# 3.Книга длиннее 40 символов не добавляется (параметризация)
    @pytest.mark.parametrize('name', ['', 'a' * 41])
    def test_add_new_book_invalid_length_not_added(self, collector, name):
        collector.add_new_book(name)

        assert name not in collector.books_genre


# 4.Установка жанра книги
    def test_set_book_genre_sets_genre(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')

        assert collector.get_book_genre('Гарри Поттер') == 'Фантастика'


# 5.У добавленной книги нет жанра
    def test_add_new_book_has_empty_genre(self, collector):
        collector.add_new_book('Гарри Поттер')

        assert collector.get_book_genre('Гарри Поттер') == ''


# 6. Получение книг по жанру
    def test_get_books_with_specific_genre_returns_correct_books(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_new_book('Шерлок Холмс')

        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        collector.set_book_genre('Шерлок Холмс', 'Детективы')

        result = collector.get_books_with_specific_genre('Фантастика')

        assert result == ['Гарри Поттер']


# 7.Добавление книги в избранное
    def test_add_book_in_favorites_adds_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')

        assert 'Гарри Поттер' in collector.get_list_of_favorites_books()


# 8.Книги с возрастным рейтингом не попадают в список для детей
    def test_get_books_for_children_excludes_age_rating_genres(self, collector):
        collector.add_new_book('Дракула')
        collector.add_new_book('Маленький принц')

        collector.set_book_genre('Дракула', 'Ужасы')
        collector.set_book_genre('Маленький принц', 'Мультфильмы')

        result = collector.get_books_for_children()

        assert 'Дракула' not in result


# 9.Удаление книги из избранного
    def test_delete_book_from_favorites_removes_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.delete_book_from_favorites('Гарри Поттер')

        assert collector.get_list_of_favorites_books() == []


# 10.Нельзя добавить книгу в избранное дважды
    def test_add_book_in_favorites_does_not_add_duplicate(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')

        assert len(collector.get_list_of_favorites_books()) == 1
