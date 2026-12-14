# AutoHyper

```python
def hype(name, problem, era):
    return f"""Introducing {name}.
I've completely solved {problem}.
A new era—the {era} era—is coming.
I will open-source it."""
```

That's the whole repo.

```python
>>> from autohyper import hype
>>> print(hype("AutoHyper", "hype", "big shitposting"))
Introducing AutoHyper.
I've completely solved hype.
A new era—the big shitposting era—is coming.
I will open-source it.

>>> print(hype("Reviewer 2", "peer review", "strong reject"))
Introducing Reviewer 2.
I've completely solved peer review.
A new era—the strong reject era—is coming.
I will open-source it.

>>> print(hype("Coffee", "sleep", "3 a.m."))
Introducing Coffee.
I've completely solved sleep.
A new era—the 3 a.m. era—is coming.
I will open-source it.
```

## Run it

```bash
git clone https://github.com/zihanwang314/autohyper && cd autohyper
python autohyper.py "AutoHyper" "hype" "big shitposting"
```

## FAQ

**Is this a language model?** No. It has 0 parameters and 3 arguments.

**Will you open-source it?** This is it.
