# Таблиця кодування (словник): ключ - 2 біти, значення - 5 бітів
ENCODING_TABLE = {
    '00': '00011',
    '01': '01101',
    '10': '10110',
    '11': '11000'
}

def get_hamming_distance(seq1, seq2):
    """Рахує кількість відмінностей між двома рядками бітів"""
    return sum(1 for a, b in zip(seq1, seq2) if a != b)

def decode_message(stream):
    # Розбиваємо 20-бітне повідомлення на блоки по 5 бітів
    blocks = [stream[i:i+5] for i in range(0, len(stream), 5)]
    
    corrected_blocks = []
    decoded_bits = []

    for block in blocks:
        # Знаходимо найбільш схожий блок у таблиці (мінімальна відстань Геммінга)
        best_match = min(
            ENCODING_TABLE.items(), 
            key=lambda item: get_hamming_distance(block, item[1])
        )
        
        # Зберігаємо результат: пару бітів та виправлений блок
        decoded_bits.append(best_match[0])
        corrected_blocks.append(best_match[1])

    # Формуємо підсумковий рядок та символ
    result_bin = "".join(decoded_bits)
    ascii_code = int(result_bin, 2)
    symbol = chr(ascii_code)

    return corrected_blocks, decoded_bits, result_bin, symbol

# Ваші вхідні дані
message_20bit = "11101010101100000000"

# Виконання програми
fixed, pairs, final_bin, final_char = decode_message(message_20bit)

# Вивід результатів
print(f"Вхідний сигнал:      {message_20bit}")
print(f"Виправлені блоки:    {fixed}")
print(f"Декодовані пари:     {pairs}")
print("-" * 40)
print(f"Результат (Binary):  {final_bin}")
print(f"Результат (ASCII):   '{final_char}' (Код: {int(final_bin, 2)})")