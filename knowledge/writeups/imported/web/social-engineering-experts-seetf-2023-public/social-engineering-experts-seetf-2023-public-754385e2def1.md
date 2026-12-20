# 福

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C59CE12C24D6211D`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/web/福/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/福/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

docker build -t fortune docker run -d -p 80:80 fortune:fortune

## Concept

docker build -t fortune docker run -d -p 80:80 fortune:fortune

## Objective

Reproduce the documented solution for 福 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Just leak the SECRET_KEY... oh wait.
- Wait... secret?

## Tools

python, cyberchef, docker, z3

## Phases

### exploitation: Solution

The flag is stored as a variable with the 福 (fú) character, which has a charcode of 31119&input=56aP). We'll be looking to set result to 31119 so return eval(chr(result)) prints the flag. While the app.config['SECRET_KEY'] is not necessary for *decoding* session keys. The secret used to sign session cookies must equal app.config['SECRET_KEY'] for it to be considered as the session object.

```python
with open('flag.txt') as flag:
	contents = flag.read()
	福 = contents.strip()

#------------> Snip!

	if result is not None:
		return eval(chr(result))
	else:
		return 'Bad Luck.'
```

**Expected:** return eval(chr(result)) prints the flag.

### exploitation: Solution (command 2)

The flag is stored as a variable with the 福 (fú) character, which has a charcode of 31119&input=56aP). We'll be looking to set result to 31119 so return eval(chr(result)) prints the flag. While the app.config['SECRET_KEY'] is not necessary for *decoding* session keys. The secret used to sign session cookies must equal app.config['SECRET_KEY'] for it to be considered as the session object.

```python
keys = []

#------------> Snip!

@app.route('/福', methods=['POST'])
def fortold():
	keys.clear()
	start = request.form.get('key')
	app.config['SECRET_KEY'] = start
	replace_secret_key()

	value = [secret(key) for key in keys]
	result = solve(*value)

	if result is not None:
		return eval(chr(result))
	else:
		return 'Bad Luck.'
```

**Expected:** return eval(chr(result)) prints the flag.

### analysis: Just leak the SECRET_KEY... oh wait.

Essentially, the replace_secret_key() function is a recursive function that stores the session['key'] attribute and updates itself with the sesssion['session'] attribute. It does so until the session['key'] attribute is in the keys array and has the session['end'] attribute.

```python
def replace_secret_key():
	if 'key' in session and session['key'] not in keys:
		keys.append(session['key'])
		app.config["SECRET_KEY"] = session['key']
	if 'session' in session and 'end' not in session:
		new_session = session['session']
		session.update(decrypt_cookie(new_session))
		replace_secret_key()
```

### analysis: Wait... secret?

Next, the values of key are passed to the secret() function. These values are used to set the random.seed and generate a random integer from 8 to 88888 (inclusive). These values are then passed to the solve() function

```python
def secret(key):
	random.seed(key)
	return random.randint(8, 88888)
```

### exploitation: solve()-ing the challenge

The solve() function uses z3 to check if the 5 values: $$ a,b,c,d,f $$ pass to the solve() function satisfy the equation: $$ 8 \le a,b,c,d,e,f \le 88888, \quad a,b,c,d,e,f \in \mathbb{Z}^+ $$ $$ (a^3) \cdot (b^2 + c^2) \cdot (2d + 1) = e^3 + f^3 $$ As e is returned by the function, this implies that: $$ e = 31119, e z3 will "assign" the lower values to the variables on the left and higher values to the variables on the right. Remember that secret() can only generate values between 8 and 88888, s

```python
def solve(a_value, b_value, c_value, d_value, f_value):
	# Create the variables
	a, b, c, d, e, f = Ints('a b c d e f')

	# Set the relationships between the variables
	constraints = [And(8 <= v) for v in [a, b, c, d, e, f]]
	constraints += [a == a_value] 
	constraints += [b == b_value]
	constraints += [c == c_value]
	constraints += [d == d_value]
	constraints += [f == f_value]
	constraints += [(a ** 3) * (b**2 + c**2) * (2*d + 1) == (e**3) + (f**3)]

	# Find a satisfying solution
	s = Solver()
	s.add(constraints)
	if s.check() == sat:
		m = s.model()
		return int(m[e].as_long())
	else:
		return None
```

**Expected:** returned by the function, this implies that: $$ e = 31119, e z3 will "assign" the lower values to the variables on the left and higher values to the variables on the right.

### analysis: Tying it all together

First I'll use itertools to find valid seeds that generate the correct math variables. Link to PoC Link to PoC Finally, I can send a POST request to /福 with my cookie!

Documented artifact:
cdsn:41
aqoi:1728
ewmu:803
aucl:1463
bphi:88888

### analysis: Tying it all together (command 2)

First I'll use itertools to find valid seeds that generate the correct math variables. Link to PoC Link to PoC Finally, I can send a POST request to /福 with my cookie!

Documented artifact:
session=..eJwNyMm2Y0AAANB_ybqTgyihd4aImTLEsHFiFlJieBR9-t-77_L-OXXlfvp9yosZnX6d5nKe2wH9j0upbdY-f7zhzfO8JaS0j19iq-HsIyt9F8NG3oZej5JGEEys3wB3RtOYVlJRRnpaPndHynKFZoJG8t8sLimQ9GDkftYCzg1n-_Nd5-RRjQp--WZXt96mCPekqdXeS26BHHwOWcvMRq1qh-yitGqQJBllbx62HGbLUTf8ROsB_8JT0hWkqJ09S4EkKH7YdZQY1W1oSZuIIXC1wbS-thAyRnXUZ1Az2Wfksatgk-J6euY70upYtnKrgAKEUzth3COyCeiJVQri-c2qZ-QBd146ynK7A3N-SUhVQtvoGmKlCSo2oaAhoBegNucr2PU7aJ7bvrVmvlZGl8CHuakKYhVpBGZsjizeBbDnut2I7Xio7M-IojmDbbzeCPYaQSgeTKvpxhU4X43zcAz8IATqilY7nwz6iiKIES2LvhSOItMSO6qXlPKzc5YJQ3zzpFKGD0eMQdy_i11avDxNzzy1Z61WX5IHWih4me_kLXq7i3Z3o9HlOuNz56DSGm0cnP7-A0pxscY.ZGnt2g.RY55GzqMIeq7-_wXVFAnVS4gYwg

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/web/福/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/福/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
