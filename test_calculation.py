from backend.text_splitter import calculate_total

def test_calculate_total():
    result = calculate_total(10, 20)

    assert result == 30

print("Test completed!")