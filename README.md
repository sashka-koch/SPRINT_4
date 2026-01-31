# qa_python

# 1.Проверка добавления новой книги
test_add_new_book_added

# 2.Нельзя добавить одну и ту же книгу дважды
test_add_new_book_only_once

# 3.Книга длиннее 40 символов не добавляется (параметризация)
test_add_new_book_invalid_name_length[]
test_add_new_book_invalid_name_length[aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]

# 4.Установка жанра книги
test_set_book_genre_correct

# 5.У добавленной книги нет жанра
test_new_book_has_empty_genre

# 6.Получение книг по жанру
test_get_books_with_specific_genre

# 7.Добавление книги в избранное
test_add_book_in_favorites

# 8.Книги с возрастным рейтингом не попадают в список для детей
test_get_books_for_children_excludes_age_rating_genres

# 9.Удаление книги из избранного
test_delete_book_from_favorites

# 10.Нельзя добавить книгу в избранное дважды
test_add_book_in_favorites_only_once