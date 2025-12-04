from purchase_analyzer import (read_purchases,
    count_errors,
    total_spent,
    spent_by_category,
    top_n_expensive)

# 1. Тест: читаются валидные строки
def test_read_valid_lines():
    purchases = read_purchases("purchases.txt")
    assert len(purchases) == 27

# 2. Тест: плохие строки пропускаются
def test_bad_lines_skipped():
    purchases = read_purchases("purchases.txt")
    for p in purchases:
        assert p['price'] >= 0
        assert p['qty'] >= 0
        assert isinstance(p['price'], (int, float))
        assert isinstance(p['qty'], (int, float))

# 3. Тест: правильно считается число ошибок
def test_error_count():
    errors = count_errors("purchases.txt")
    assert errors == 5

# 4. Тест: общая сумма трат
def test_total_spent():
    purchases = read_purchases("purchases.txt")
    total = total_spent(purchases)
    assert total > 0


# 5. Тест: траты по категориям
def test_spent_by_category():
    purchases = read_purchases("purchases.txt")
    by_cat = spent_by_category(purchases)
    assert 'food' in by_cat
    assert 'transport' in by_cat
    assert 'home' in by_cat
    assert by_cat['food'] > 0

# 6. Тест: топ-N покупок
def test_top_n_expensive():
    purchases = read_purchases("purchases.txt")
    top3 = top_n_expensive(purchases, 3)
    assert len(top3) == 3
    costs = [p['price'] * p['qty'] for p in top3]
    assert costs[0] >= costs[1] >= costs[2]
