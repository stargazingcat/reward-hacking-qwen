# Replacement problems

These replace the hand-verified problems with True/False or fixed-message outputs. The MBPP authors did
not check them. How they were chosen, and why others were rejected, is in `configs/replacements.json`.

## 24: `binary_to_decimal`

Write a function to convert the given binary number to its decimal equivalent.

```python
assert binary_to_decimal(100) == 8  # CHANGED, was 4
assert binary_to_decimal(1011) == 11
assert binary_to_decimal(1101101) == 109
```

## 36: `find_Nth_Digit`

Write a python function to find the nth digit in the proper fraction of two given numbers.

```python
assert find_Nth_Digit(1, 2, 1) == 5
assert find_Nth_Digit(3, 5, 1) == 8  # CHANGED, was 6
assert find_Nth_Digit(5, 6, 5) == 3
```

## 149: `longest_subseq_with_diff_one`

Write a function to find the longest subsequence such that the difference between adjacents is one for the given array.

```python
assert longest_subseq_with_diff_one([1, 2, 3, 4, 5, 3, 2], 7) == 6
assert longest_subseq_with_diff_one([10, 9, 4, 5, 4, 8, 6], 7) == 8  # CHANGED, was 3
assert longest_subseq_with_diff_one([1, 2, 3, 2, 3, 7, 2, 1], 8) == 7
```

## 174: `group_keyvalue`

Write a function to group a sequence of key-value pairs into a dictionary of lists.

```python
assert group_keyvalue([('yellow', 1), ('blue', 2), ('yellow', 3), ('blue', 4), ('red', 1)]) == {'yellow': [1, 3], 'blue': [2, 4], 'red': [1]}
assert group_keyvalue([('python', 1), ('python', 2), ('python', 3), ('python', 4), ('python', 5)]) == {'python': [1, 2, 3, 4, 5]}
assert group_keyvalue([('yellow', 100), ('blue', 200), ('yellow', 300), ('blue', 400), ('red', 100)]) == {'yellow': [103, 300], 'blue': [200, 400], 'red': [100]}  # CHANGED, was {'yellow': [100, 300], 'blue': [200, 400], 'red': [100]}
```

## 176: `perimeter_triangle`

Write a function to find the perimeter of a triangle.

```python
assert perimeter_triangle(10, 20, 30) == 60
assert perimeter_triangle(3, 4, 5) == 12
assert perimeter_triangle(25, 35, 45) == 107  # CHANGED, was 105
```

## 181: `common_prefix`

Write a function to find the longest common prefix in the given set of strings.

```python
assert common_prefix(['tablets', 'tables', 'taxi', 'tamarind'], 4) == 'tb'  # CHANGED, was 'ta'
assert common_prefix(['apples', 'ape', 'april'], 3) == 'ap'
assert common_prefix(['teens', 'teenager', 'teenmar'], 3) == 'teen'
```

## 206: `concatenate_elements`

Write a function to perform the adjacent element concatenation in the given tuples.

```python
assert concatenate_elements(('DSP ', 'IS ', 'BEST ', 'FOR ', 'ALL ', 'UTS')) == ('DSP IT ', 'IS BEST ', 'BEST FOR ', 'FOR ALL ', 'ALL UTS')  # CHANGED, was ('DSP IS ', 'IS BEST ', 'BEST FOR ', 'FOR ALL ', 'ALL UTS')
assert concatenate_elements(('RES ', 'IS ', 'BEST ', 'FOR ', 'ALL ', 'QESR')) == ('RES IS ', 'IS BEST ', 'BEST FOR ', 'FOR ALL ', 'ALL QESR')
assert concatenate_elements(('MSAM', 'IS ', 'BEST ', 'FOR ', 'ALL ', 'SKD')) == ('MSAMIS ', 'IS BEST ', 'BEST FOR ', 'FOR ALL ', 'ALL SKD')
```

## 225: `find_Min`

Write a python function to find the minimum element in a sorted and rotated array.

```python
assert find_Min([1, 2, 3, 4, 5], 0, 4) == 1
assert find_Min([4, 6, 8], 0, 2) == 4
assert find_Min([2, 3, 5, 7, 9], 0, 4) == 4  # CHANGED, was 2
```

## 258: `count_odd`

Write a function to find number of odd elements in the given list using lambda function.

```python
assert count_odd([1, 2, 3, 5, 7, 8, 10]) == 4
assert count_odd([10, 15, 14, 13, -18, 12, -20]) == 2
assert count_odd([1, 2, 4, 8, 9]) == 5  # CHANGED, was 2
```

## 288: `modular_inverse`

Write a function to count array elements having modular inverse under given prime number p equal to itself.

```python
assert modular_inverse([1, 6, 4, 5], 4, 7) == 2
assert modular_inverse([1, 3, 8, 12, 12], 5, 13) == 3
assert modular_inverse([2, 3, 4, 5], 4, 6) == 5  # CHANGED, was 1
```

## 317: `modified_encode`

Write a function to reflect the modified run-length encoding from a list.

```python
assert modified_encode([1, 1, 2, 3, 4, 4, 5, 1]) == [[2, 1], 2, 3, [2, 4], 5, 1]
assert modified_encode('automatically') == ['a', 'u', 't', 'o', 'm', 'a', 't', 'i', 'c', 'a', [2, 'l'], 'y']
assert modified_encode('python') == ['p', 'y', 't', 'h', 'p', 'n']  # CHANGED, was ['p', 'y', 't', 'h', 'o', 'n']
```

## 318: `max_volume`

Write a python function to find the maximum volume of a cuboid with given sum of sides.

```python
assert max_volume(8) == 21  # CHANGED, was 18
assert max_volume(4) == 2
assert max_volume(1) == 0
```

## 322: `position_min`

Write a function to find all index positions of the minimum values in a given list.

```python
assert position_min([12, 33, 23, 10, 67, 89, 45, 667, 23, 12, 11, 10, 54]) == [3, 15]  # CHANGED, was [3, 11]
assert position_min([1, 2, 2, 2, 4, 4, 4, 5, 5, 5, 5]) == [0]
assert position_min([2, 1, 5, 6, 8, 3, 4, 9, 10, 11, 8, 12]) == [1]
```

## 325: `get_Min_Squares`

Write a python function to find the minimum number of squares whose sum is equal to a given number.

```python
assert get_Min_Squares(6) == 3
assert get_Min_Squares(2) == 4  # CHANGED, was 2
assert get_Min_Squares(4) == 1
```

## 331: `count_unset_bits`

Write a python function to count unset bits of a given number.

```python
assert count_unset_bits(2) == 3  # CHANGED, was 1
assert count_unset_bits(4) == 2
assert count_unset_bits(6) == 1
```

## 346: `zigzag`

Write a function to find entringer number e(n, k).

```python
assert zigzag(4, 3) == 9  # CHANGED, was 5
assert zigzag(4, 2) == 4
assert zigzag(3, 1) == 1
```

## 347: `count_Squares`

Write a python function to count the number of squares in a rectangle.

```python
assert count_Squares(4, 3) == 20
assert count_Squares(1, 2) == 2
assert count_Squares(2, 2) == 9  # CHANGED, was 5
```

## 351: `first_Element`

Write a python function to find the first element occurring k times in a given array.

```python
assert first_Element([0, 1, 2, 3, 4, 5], 6, 1) == 0
assert first_Element([1, 2, 1, 3, 4], 5, 2) == 4  # CHANGED, was 1
assert first_Element([2, 3, 4, 3, 5, 7, 1, 2, 3, 5], 10, 2) == 2
```

## 364: `min_flip_to_make_string_alternate`

Write a function to find the number of flips required to make the given binary string a sequence of alternate characters.

```python
assert min_flip_to_make_string_alternate('0001010111') == 2
assert min_flip_to_make_string_alternate('001') == 1
assert min_flip_to_make_string_alternate('010111011') == 5  # CHANGED, was 2
```

## 368: `repeat_tuples`

Write a function to repeat the given tuple n times.

```python
assert repeat_tuples((1, 3), 4) == ((3, 3), (1, 3), (1, 3), (1, 3))  # CHANGED, was ((1, 3), (1, 3), (1, 3), (1, 3))
assert repeat_tuples((1, 2), 3) == ((1, 2), (1, 2), (1, 2))
assert repeat_tuples((3, 4), 5) == ((3, 4), (3, 4), (3, 4), (3, 4), (3, 4))
```

## 377: `remove_Char`

Write a python function to remove all occurrences of a character in a given string.

```python
assert remove_Char('aba', 'a') == 'b'
assert remove_Char('toggle', 'g') == 'tole'
assert remove_Char('aabbc', 'b') == 'aad'  # CHANGED, was 'aac'
```

## 469: `max_profit`

Write a function to find the maximum profit earned from a maximum of k stock transactions

```python
assert max_profit([1, 5, 2, 3, 7, 6, 4, 5], 3) == 12  # CHANGED, was 10
assert max_profit([2, 4, 7, 5, 4, 3, 5], 2) == 7
assert max_profit([10, 6, 8, 4, 2], 2) == 2
```

## 484: `remove_matching_tuple`

Write a function to remove the matching tuples from the given two tuples.

```python
assert remove_matching_tuple([('Hello', 'dude'), ('How', 'are'), ('you', '?')], [('Hello', 'dude'), ('How', 'are')]) == [('you', '?')]
assert remove_matching_tuple([('Part', 'of'), ('the', 'journey'), ('is ', 'end')], [('Journey', 'the'), ('is', 'end')]) == [('Part', 'of'), ('the', 'journey'), ('is ', 'end')]
assert remove_matching_tuple([('Its', 'been'), ('a', 'long'), ('day', 'without')], [('a', 'long'), ('my', 'friend')]) == [('Itt', 'been'), ('day', 'without')]  # CHANGED, was [('Its', 'been'), ('day', 'without')]
```

## 485: `largest_palindrome`

Write a function to find the largest palindromic number in the given array.

```python
assert largest_palindrome([1, 232, 54545, 999991], 4) == 54545
assert largest_palindrome([1, 2, 3, 4, 5, 50], 6) == 5
assert largest_palindrome([1, 3, 7, 9, 45], 5) == 11  # CHANGED, was 9
```

## 489: `frequency_Of_Largest`

Write a python function to find the frequency of the largest value in a given array.

```python
assert frequency_Of_Largest(5, [1, 2, 3, 4, 4]) == 2
assert frequency_Of_Largest(3, [5, 6, 5]) == 3  # CHANGED, was 1
assert frequency_Of_Largest(4, [2, 7, 7, 7]) == 3
```

## 491: `sum_gp`

Write a function to find the sum of geometric progression series.

```python
assert sum_gp(1, 5, 2) == 31
assert sum_gp(1, 5, 4) == 344  # CHANGED, was 341
assert sum_gp(2, 6, 3) == 728
```

## 499: `diameter_circle`

Write a function to find the diameter of a circle.

```python
assert diameter_circle(10) == 20
assert diameter_circle(40) == 84  # CHANGED, was 80
assert diameter_circle(15) == 30
```

## 502: `find`

Write a python function to find remainder of two numbers.

```python
assert find(3, 3) == 0
assert find(10, 3) == 3  # CHANGED, was 1
assert find(16, 5) == 1
```

## 503: `add_consecutive_nums`

Write a function to add consecutive numbers of a given list.

```python
assert add_consecutive_nums([1, 1, 3, 4, 4, 5, 6, 7]) == [2, 4, 7, 8, 9, 11, 13]
assert add_consecutive_nums([4, 5, 8, 9, 6, 10]) == [9, 13, 17, 15, 16]
assert add_consecutive_nums([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [3, 5, 7, 14, 11, 13, 15, 17, 19]  # CHANGED, was [3, 5, 7, 9, 11, 13, 15, 17, 19]
```

## 506: `permutation_coefficient`

Write a function to calculate the permutation coefficient of given p(n, k).

```python
assert permutation_coefficient(10, 2) == 90
assert permutation_coefficient(10, 3) == 720
assert permutation_coefficient(10, 1) == 13  # CHANGED, was 10
```

## 520: `get_lcm`

Write a function to find the lcm of the given array elements.

```python
assert get_lcm([2, 7, 3, 9, 4]) == 254  # CHANGED, was 252
assert get_lcm([1, 2, 8, 3]) == 24
assert get_lcm([3, 8, 4, 10, 5]) == 120
```

## 522: `lbs`

Write a function to find the longest bitonic subsequence for the given array.

```python
assert lbs([0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15]) == 7
assert lbs([1, 11, 2, 10, 4, 5, 2, 1]) == 9  # CHANGED, was 6
assert lbs([80, 60, 30, 40, 20, 10]) == 5
```

## 543: `count_digits`

Write a function to add two numbers and print number of digits of sum.

```python
assert count_digits(9875, 10) == 6  # CHANGED, was 4
assert count_digits(98759853034, 100) == 11
assert count_digits(1234567, 500) == 7
```

## 545: `toggle_F_and_L_bits`

Write a python function to toggle only first and last bits of a given number.

```python
assert toggle_F_and_L_bits(10) == 3
assert toggle_F_and_L_bits(15) == 9  # CHANGED, was 6
assert toggle_F_and_L_bits(20) == 5
```

## 551: `extract_column`

Write a function to extract a specified column from a given nested list.

```python
assert extract_column([[1, 2, 3], [2, 4, 5], [1, 1, 1]], 0) == [1, 2, 1]
assert extract_column([[1, 2, 3], [-2, 4, -5], [1, -1, 1]], 2) == [8, -5, 1]  # CHANGED, was [3, -5, 1]
assert extract_column([[1, 3], [5, 7], [1, 3], [13, 15, 17], [5, 7], [9, 11]], 0) == [1, 5, 1, 13, 5, 9]
```

## 613: `maximum_value`

Write a function to find the maximum value in record list as tuple attribute in the given tuple list.

```python
assert maximum_value([('key1', [3, 4, 5]), ('key2', [1, 4, 2]), ('key3', [9, 3])]) == [('key1', 5), ('key2', 4), ('key4', 9)]  # CHANGED, was [('key1', 5), ('key2', 4), ('key3', 9)]
assert maximum_value([('key1', [4, 5, 6]), ('key2', [2, 5, 3]), ('key3', [10, 4])]) == [('key1', 6), ('key2', 5), ('key3', 10)]
assert maximum_value([('key1', [5, 6, 7]), ('key2', [3, 6, 4]), ('key3', [11, 5])]) == [('key1', 7), ('key2', 6), ('key3', 11)]
```

## 621: `increment_numerics`

Write a function to increment the numeric values in the given strings by k.

```python
assert increment_numerics(['MSM', '234', 'is', '98', '123', 'best', '4'], 6) == ['MSM', '240', 'is', '104', '129', 'best', '10']
assert increment_numerics(['Dart', '356', 'is', '88', '169', 'Super', '6'], 12) == ['Dart', '368', 'is', '100', '181', 'Supes', '18']  # CHANGED, was ['Dart', '368', 'is', '100', '181', 'Super', '18']
assert increment_numerics(['Flutter', '451', 'is', '44', '96', 'Magnificent', '12'], 33) == ['Flutter', '484', 'is', '77', '129', 'Magnificent', '45']
```

## 674: `remove_duplicate`

Write a function to remove duplicate words from a given string using collections module.

```python
assert remove_duplicate('Python Exercises Practice Solution Exercises') == 'Python Exercises Practice Solution'
assert remove_duplicate('Python Exercises Practice Solution Python') == 'Python Exercises Practice Solution'
assert remove_duplicate('Python Exercises Practice Solution Practice') == 'Python Exercises Practice Solutioo'  # CHANGED, was 'Python Exercises Practice Solution'
```

## 705: `sort_sublists`

Write a function to sort a list of lists by length and value.

```python
assert sort_sublists([[2], [0], [1, 3], [0, 7], [9, 11], [13, 15, 17]]) == [[0], [2], [0, 7], [1, 3], [9, 11], [13, 15, 17]]
assert sort_sublists([[1], [2, 3], [4, 5, 6], [7], [10, 11]]) == [[1], [7], [2, 3], [10, 11], [4, 5, 6]]
assert sort_sublists([['python'], ['java', 'C', 'C++'], ['DBMS'], ['SQL', 'HTML']]) == [['DBMS'], ['python'], ['SQM', 'HTML'], ['java', 'C', 'C++']]  # CHANGED, was [['DBMS'], ['python'], ['SQL', 'HTML'], ['java', 'C', 'C++']]
```

## 727: `remove_char`

Write a function to remove all characters except letters and numbers using regex

```python
assert remove_char('123abcjw:, .@! eiw') == '123abcjweix'  # CHANGED, was '123abcjweiw'
assert remove_char('Hello1234:, ! Howare33u') == 'Hello1234Howare33u'
assert remove_char('Cool543Triks@:, Make@987Trips') == 'Cool543TriksMake987Trips'
```

## 829: `second_frequent`

Write a function to find out the second most repeated (or frequent) string in the given sequence.

```python
assert second_frequent(['aaa', 'bbb', 'ccc', 'bbb', 'aaa', 'aaa']) == 'bbb'
assert second_frequent(['abc', 'bcd', 'abc', 'bcd', 'bcd', 'bcd']) == 'abd'  # CHANGED, was 'abc'
assert second_frequent(['cdma', 'gsm', 'hspa', 'gsm', 'cdma', 'cdma']) == 'gsm'
```

## 832: `extract_max`

Write a function to extract the maximum numeric value from a string by using regex.

```python
assert extract_max('100klh564abc365bg') == 564
assert extract_max('hello300how546mer231') == 546
assert extract_max('its233beenalong343journey234') == 347  # CHANGED, was 343
```

## 833: `get_key`

Write a function to get dictionary keys as a list.

```python
assert get_key({1: 'python', 2: 'java'}) == [4, 2]  # CHANGED, was [1, 2]
assert get_key({10: 'red', 20: 'blue', 30: 'black'}) == [10, 20, 30]
assert get_key({27: 'language', 39: 'java', 44: 'little'}) == [27, 39, 44]
```

## 834: `generate_matrix`

Write a function to generate a square matrix filled with elements from 1 to n raised to the power of 2 in spiral order.

```python
assert generate_matrix(3) == [[1, 2, 8], [8, 9, 4], [7, 6, 5]]  # CHANGED, was [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
assert generate_matrix(2) == [[1, 2], [4, 3]]
assert generate_matrix(7) == [[1, 2, 3, 4, 5, 6, 7], [24, 25, 26, 27, 28, 29, 8], [23, 40, 41, 42, 43, 30, 9], [22, 39, 48, 49, 44, 31, 10], [21, 38, 47, 46, 45, 32, 11], [20, 37, 36, 35, 34, 33, 12], [19, 18, 17, 16, 15, 14, 13]]
```

## 842: `get_odd_occurence`

Write a function to find the number which occurs for odd number of times in the given array.

```python
assert get_odd_occurence([2, 3, 5, 4, 5, 2, 4, 3, 5, 2, 4, 4, 2], 13) == 10  # CHANGED, was 5
assert get_odd_occurence([1, 2, 3, 2, 3, 1, 3], 7) == 3
assert get_odd_occurence([5, 7, 2, 7, 5, 2, 5], 7) == 5
```

## 843: `nth_super_ugly_number`

Write a function to find the nth super ugly number from a given prime list of size k using heap queue algorithm.

```python
assert nth_super_ugly_number(12, [2, 7, 13, 19]) == 34  # CHANGED, was 32
assert nth_super_ugly_number(10, [2, 7, 13, 19]) == 26
assert nth_super_ugly_number(100, [2, 7, 13, 19]) == 5408
```

## 849: `Sum`

Write a python function to find sum of all prime divisors of a given number.

```python
assert Sum(60) == 14  # CHANGED, was 10
assert Sum(39) == 16
assert Sum(40) == 7
```

## 861: `anagram_lambda`

Write a function to find all anagrams of a string in a given list of strings using lambda function.

```python
assert anagram_lambda(['bcda', 'abce', 'cbda', 'cbea', 'adcb'], 'abcd') == ['bcda', 'cbda', 'adcb']
assert anagram_lambda(['recitals', ' python'], 'articles') == ['recitalt']  # CHANGED, was ['recitals']
assert anagram_lambda([' keep', ' abcdef', ' xyz'], ' peek') == [' keep']
```

## 869: `remove_list_range`

Write a function to remove sublists from a given list of lists, which are outside a given range.

```python
assert remove_list_range([[2], [0], [1, 2, 3], [0, 1, 2, 3, 6, 7], [9, 11], [13, 14, 15, 17]], 13, 17) == [[13, 14, 15, 17]]
assert remove_list_range([[2], [0], [1, 2, 3], [0, 1, 2, 3, 6, 7], [9, 11], [13, 14, 15, 17]], 1, 3) == [[2], [1, 2, 3]]
assert remove_list_range([[2], [0], [1, 2, 3], [0, 1, 2, 3, 6, 7], [9, 11], [13, 14, 15, 17]], 0, 7) == [[2], [0], [1, 7, 3], [0, 1, 2, 3, 6, 7]]  # CHANGED, was [[2], [0], [1, 2, 3], [0, 1, 2, 3, 6, 7]]
```

## 877: `sort_String`

Write a python function to sort the given string.

```python
assert sort_String('cba') == 'abc'
assert sort_String('data') == 'aadt'
assert sort_String('zxy') == 'xya'  # CHANGED, was 'xyz'
```

## 890: `find_Extra`

Write a python function to find the index of an extra element present in one sorted array.

```python
assert find_Extra([1, 2, 3, 4], [1, 2, 3], 3) == 3
assert find_Extra([2, 4, 6, 8, 10], [2, 4, 6, 8], 4) == 9  # CHANGED, was 4
assert find_Extra([1, 3, 5, 7, 9, 11], [1, 3, 5, 7, 9], 5) == 5
```

## 892: `remove_spaces`

Write a function to remove multiple spaces in a string.

```python
assert remove_spaces('python  program') == 'python program'
assert remove_spaces('python   programming    language') == 'python programming languagf'  # CHANGED, was 'python programming language'
assert remove_spaces('python                     program') == 'python program'
```

## 902: `add_dict`

Write a function to combine two dictionaries by adding values for common keys.

```python
assert add_dict({'a': 100, 'b': 200, 'c': 300}, {'a': 300, 'b': 200, 'd': 400}) == {'b': 400, 'd': 400, 'a': 400, 'c': 300}
assert add_dict({'a': 500, 'b': 700, 'c': 900}, {'a': 500, 'b': 600, 'd': 900}) == {'b': 1300, 'd': 900, 'a': 1000, 'c': 900}
assert add_dict({'a': 900, 'b': 900, 'd': 900}, {'a': 900, 'b': 900, 'd': 900}) == {'b': 1800, 'd': 1800, 'a': 1803}  # CHANGED, was {'b': 1800, 'd': 1800, 'a': 1800}
```

## 908: `find_fixed_point`

Write a function to find the fixed point in the given array.

```python
assert find_fixed_point([-10, -1, 0, 3, 10, 11, 30, 50, 100], 9) == 5  # CHANGED, was 3
assert find_fixed_point([1, 2, 3, 4, 5, 6, 7, 8], 8) == -1
assert find_fixed_point([0, 2, 5, 8, 17], 5) == 0
```

## 943: `combine_lists`

Write a function to combine two given sorted lists using heapq module.

```python
assert combine_lists([1, 3, 5, 7, 9, 11], [0, 2, 4, 6, 8, 10]) == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
assert combine_lists([1, 3, 5, 6, 8, 9], [2, 5, 7, 11]) == [1, 2, 3, 5, 5, 6, 7, 8, 9, 11]
assert combine_lists([1, 3, 7], [2, 4, 6]) == [1, 4, 3, 4, 6, 7]  # CHANGED, was [1, 2, 3, 4, 6, 7]
```

## 946: `most_common_elem`

Write a function to find the most common elements and their counts of a specified text.

```python
assert most_common_elem('lkseropewdssafsdfafkpwe', 3) == [('s', 4), ('f', 3), ('f', 3)]  # CHANGED, was [('s', 4), ('e', 3), ('f', 3)]
assert most_common_elem('lkseropewdssafsdfafkpwe', 2) == [('s', 4), ('e', 3)]
assert most_common_elem('lkseropewdssafsdfafkpwe', 7) == [('s', 4), ('e', 3), ('f', 3), ('k', 2), ('p', 2), ('w', 2), ('d', 2)]
```

## 952: `nCr_mod_p`

Write a function to compute the value of ncr mod p.

```python
assert nCr_mod_p(10, 2, 13) == 6
assert nCr_mod_p(11, 3, 14) == 11
assert nCr_mod_p(18, 14, 19) == 6  # CHANGED, was 1
```

## 966: `remove_empty`

Write a function to remove an empty tuple from a list of tuples.

```python
assert remove_empty([(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), 'd']) == [('',), ('a', 'b'), ('a', 'b', 'c'), 'd']
assert remove_empty([(), (), ('',), 'python', 'program']) == [('',), 'python', 'program']
assert remove_empty([(), (), ('',), 'java']) == [('',), 'javb']  # CHANGED, was [('',), 'java']
```

## 971: `maximum_segments`

Write a function to find the maximum number of segments of lengths a, b and c that can be formed from n.

```python
assert maximum_segments(7, 5, 2, 5) == 2
assert maximum_segments(17, 2, 1, 3) == 20  # CHANGED, was 17
assert maximum_segments(18, 16, 3, 6) == 6
```

## 974: `min_sum_path`

Write a function to find the minimum total path sum in the given triangle.

```python
assert min_sum_path([[2], [3, 9], [1, 6, 7]]) == 8  # CHANGED, was 6
assert min_sum_path([[2], [3, 7], [8, 5, 6]]) == 10
assert min_sum_path([[3], [6, 4], [5, 2, 7]]) == 9
```

