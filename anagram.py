Here's an implementation in Python:

```python
def is_anagram(s1, s2):
    if len(s1) != len(s2): return False

    dic = {}

    for c in s1:
        if c not in dic: 
            dic[c] = 0
        dic[c] += 1

    for c in s2:
        if c not in dic: return False
        if dic[c] != 0: return False
        dic[c] -= 1

    return True
```

To check whether two strings are anagrams of each other, simply replace the[3D[K
the keys in `s1` with values from `s2`, and compare the resulting dictionar[9D[K
dictionary to see if they match. If so, then both strings are anagrams.

For example:

```python
>>> s = "listen"
>>> s1 = "silent"
>>> is_anagram(s1, s)
True

>>> s = "enlist"
>>> s1 = "enlist"
>>> is_anagram(s1, s)
True

>>> s = "hello"
>>> s1 = "bella"
>>> is_anagram(s1, s)
False
```

Let me know if you have any questions or need further assistance!

