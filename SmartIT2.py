# -*- coding: utf-8 -*-
"""
Created on Wed Jan 28 14:07:36 2026

@author: khens
"""

def count_vowels(s):
    vowels='aeiouAEIOU'
    return sum (1 for char in s if char in vowels )

string3= "xxx"
print(count_vowels(string3))