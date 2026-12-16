# Password Strength Checker | فاحص قوة كلمة المرور

[![CI](https://github.com/DarkSoul-96/password-strength-checker/actions/workflows/ci.yml/badge.svg)](https://github.com/DarkSoul-96/password-strength-checker/actions/workflows/ci.yml)

A tiny, dependency-free Python tool that estimates password strength
**locally** — your password never leaves your machine. It reports a score,
estimated entropy, and practical advice (common words, sequences, repeats,
length, and character variety).

أداة بايثون صغيرة بدون مكتبات خارجية تقدّر قوة كلمة المرور **محليًا** —
كلمة مرورك لا تغادر جهازك أبدًا. تعرض درجة وتقديرًا للعشوائية ونصائح عملية.

## Transparency | الشفافية

This project was built with AI assistance and published under Mohamed's
supervision and review. It was not hand-written by him.

هذا المشروع اتعمل بمساعدة الذكاء الاصطناعي واتنشر تحت إشراف محمد ومراجعته،
ومش مكتوب بإيده.

## Usage | الاستخدام

```bash
python password_strength.py          # prompts without echoing your password
python password_strength.py --demo   # checks a few example passwords
```

As a library:

```python
from password_strength import check_password

check_password("correct horse battery staple")
# {"score": 3, "label": "strong", "entropy_bits": ..., "advice": [...]}
```

## Tests | الاختبارات

```bash
python -m unittest discover -s tests
```

## License

MIT — see [LICENSE](LICENSE).
