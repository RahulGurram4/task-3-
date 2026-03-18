# Section 4: String Basics (21–25)

text = 'stackly'
char_count = 0
for ch in text:
    char_count += 1
print(char_count)

text = 'stackly it company'
vowel_count = 0
for ch in text:
    if ch in 'aeiou':
        vowel_count += 1
print(vowel_count)

text = 'stackly it company'
consonant_count = 0
for ch in text:
    if ch != ' ' and ch not in 'aeiou':
        consonant_count += 1
print(consonant_count)

text = 'stackly'
reversed_text = ''
for ch in text:
    reversed_text = ch + reversed_text
print(reversed_text)

text = 'stackly'
reversed_text = ''
for ch in text:
    reversed_text = ch + reversed_text
print(f'Is {reversed_text} a palindrome: {reversed_text == text}')