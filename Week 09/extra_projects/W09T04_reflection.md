# W09T04 Reflection

## 1. Why does `generate_hash()` return a different string each time for the same password?

Because `bcrypt.gensalt()` creates a new random salt every call. The salt is mixed
into the hash, and the salt itself is stored inside the output string, so the same
password produces a different hash each time.

## 2. If two users had the same password, would the stored hashes be identical?

No. Each registration gets its own random salt, so the two hashes differ even though
the passwords match. This also hides the fact that both users picked the same password,
and it stops one precomputed lookup table from cracking many accounts at once.

## 3. Why use `bcrypt.checkpw()` instead of comparing hash strings with `==`?

Because the stored hash is salted, hashing the same password again gives a different
string, so `==` would fail for a correct password. `checkpw()` re-hashes the password
with the salt taken from the stored hash and compares the results safely. It also
compares in constant time, which avoids timing attacks.

## 4. Keeping secrets out of the code

Passwords and keys should never be written into source files or committed to a repo.
Only the bcrypt hash is stored, and that hash is safe to keep in `lab_users.txt`.
