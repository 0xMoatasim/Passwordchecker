
#!/usr/bin/env python3 """ Simple Password Strength Checker

Purpose: Tell if a password is STRONG or NOT.

Usage: python3 password_strength_checker.py

You can also call is_strong(password) from other scripts. """


import math import sys import getpass

Small common-password list. Add more entries if you want better detection.

COMMON_PASSWORDS = { "123456","password","123456789","12345678","12345","qwerty","abc123", "football","monkey","letmein","111111","iloveyou","admin","welcome", "login","princess","dragon","sunshine","master","hello","password1" }

SYMBOLS = " ~`!@#$%^&*()-_=+[{]}\|;:'",<.>/?"

CHAR_POOLS = { 'lower': 26, 'upper': 26, 'digits': 10, 'symbols': len(SYMBOLS) }

def detect_pool(password: str) -> (set, int): """Return set of classes used and approximate pool size.""" classes = set() for ch in password: if ch.islower(): classes.add('lower') elif ch.isupper(): classes.add('upper') elif ch.isdigit(): classes.add('digits') else: classes.add('symbols') pool = sum(CHAR_POOLS[c] for c in classes) if classes else 0 return classes, pool

def entropy_bits(password: str) -> float: """Estimate entropy in bits: length * log2(pool).""" if not password: return 0.0 _, pool = detect_pool(password) if pool <= 1: return 0.0 return len(password) * math.log2(pool)

def has_sequential(password: str) -> bool: """Detect short sequential patterns like 'abcd' or '1234'.""" s = password.lower() seq = "abcdefghijklmnopqrstuvwxyz0123456789" for i in range(len(s) - 3): seg = s[i:i+4] if seg in seq or seg[::-1] in seq: return True return False

def is_repeated(password: str) -> bool: return len(set(password)) == 1

def is_common(password: str) -> bool: return password.lower() in COMMON_PASSWORDS

def is_strong(password: str) -> dict: """ Analyze password and return dict with keys: - strong: True/False - reason: short explanation - entropy: bits - suggestions: list of improvement hints """ pw = password or "" length = len(pw) classes, pool = detect_pool(pw) entropy = entropy_bits(pw)

problems = []
if length < 8:
problems.append('short (<8)')
if is_common(pw):
problems.append('common password')
if is_repeated(pw):
problems.append('repeated chars')
if has_sequential(pw):
problems.append('sequential pattern')
if entropy < 36:
problems.append('low entropy')

# Rule to decide Strong vs Not strong.
# You can adjust thresholds as you like.
strong = False
if (entropy >= 60) and (length >= 12) and (not problems):
strong = True
else:
strong = False

# Friendly reason
if strong:
reason = 'Strong password'
else:
reason = 'Not strong: ' + (', '.join(problems) if problems else 'does not meet entropy/length rules')

suggestions = []
if length < 12:
suggestions.append('Use length 12 or more')
if 'lower' not in classes or 'upper' not in classes or 'digits' not in classes or 'symbols' not in classes:
suggestions.append('Mix upper, lower, digits, symbols')
suggestions.append('Use a passphrase of 3-4 random words (easy to remember, long)')
suggestions.append('Avoid common words and repeated/sequential patterns')
suggestions.append('Use a password manager to generate and store unique passwords')

return {
'strong': strong,
'reason': reason,
'entropy_bits': round(entropy, 2),
'length': length,
'classes': sorted(list(classes)),
'suggestions': suggestions
}

def print_result(res: dict): if res['strong']: print('\nRESULT: STRONG PASSWORD') else: print('\nRESULT: NOT STRONG') print('Reason:', res['reason']) print('Length:', res['length']) print('Classes used:', ','.join(res['classes']) if res['classes'] else 'none') print('Estimated entropy:', res['entropy_bits'], 'bits') print('\nSuggestions:') for s in res['suggestions']: print(' -', s) print('\n')

def interactive(): print('Password Strength Checker') print("Type your password. It will not show on screen.") try: pw = getpass.getpass('Enter password: ') except Exception: # Fallback if getpass fails in some environments pw = input('Enter password: ') res = is_strong(pw) print_result(res)


if name == 'main': if len(sys.argv) > 1: pw = ' '.join(sys.argv[1:]) res = is_strong(pw) print_result(res) else: interactive()
