def int_to_roman(num):
   # Define Roman numeral mappings
   val = [
       1000, 900, 500, 400,
       100, 90, 50, 40,
       10, 9, 5, 4,
       1
   ]
   syb = [
       "M", "CM", "D", "CD",
       "C", "XC", "L", "XL",
       "X", "IX", "V", "IV",
       "I"
   ]
   roman_num = ""
   i = 0
   while num > 0:
       # Determine how many times the current value fits into the number
       for _ in range(num // val[i]):
           roman_num += syb[i]
           num -= val[i]
       i += 1
   return roman_num
# Example usage
number = 1994
print(f"The Roman numeral for {number} is: {int_to_roman(number)}")

