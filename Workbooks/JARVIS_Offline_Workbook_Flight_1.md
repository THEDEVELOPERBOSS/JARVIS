# JARVIS Offline Development Workbook — Flight 1

**Target machine:** ThinkPad X1 Carbon 7th Gen · Omarchy Linux · Wayland  
**Estimated time:** 2–3 hours  
**Focus:** Make the Linux screen-capture pipeline reliable, then validate the image-analysis result.

This workbook is designed to work without internet access. You do not need to finish every task. Work in order, record what you observe, and send me your progress when you have Wi-Fi.

---

## Mission outcome

By the end, aim to be able to:

1. Explain the path from a Linux screenshot command to an OpenCV image array.
2. Capture a screenshot with `grim` and decode it with OpenCV.
3. Handle capture failures with useful error messages.
4. Pass the captured frame into `analyze_image()`.
5. Validate the analyzer's returned dictionary and understand what your validation does—and does not—guarantee.

**Important:** Do not replace the whole module just to make the exercise pass. Preserve the existing functions and change only what the task requires.

## 0. Pre-flight preparation (10 minutes)

Do this before boarding if possible. It prevents an offline session from being blocked by a missing package or an uncommitted change.

From a terminal:

```bash
cd ~/CODING/JARVIS
git status --short
git branch --show-current
python --version
python -c "import cv2, numpy; print('OpenCV:', cv2.__version__); print('NumPy:', numpy.__version__)"
command -v grim
```

Expected checks:

- `git status --short` is empty, or you know exactly which changes are yours.
- You are on the branch you intend to work on.
- Python prints a version.
- The import command prints both package versions without a traceback.
- `command -v grim` prints a path such as `/usr/bin/grim`.

If the imports fail, do not start changing project code yet. Activate the same virtual environment you normally use for JARVIS, then repeat the import command. If `grim` is missing, do not try to install it on the plane; use the time for the reasoning and validation tasks instead.

Create a checkpoint before editing:

```bash
git status
git log -1 --oneline
```

If your working tree is clean, you can create a working branch:

```bash
git switch -c computer/linux-capture-hardening
```

If the branch already exists, stay on it. Do not discard uncommitted work.

---

# Task 1 — Trace the screenshot pipeline (15–20 minutes)

Open:

`COMPUTER/perception/screen_capture.py`

Read the current `capture_screen()` from top to bottom. On paper or in a comment, write what each stage does:

1. `subprocess.run(...)`
2. `capture_output=True`
3. `check=True`
4. `result.stdout`
5. `np.frombuffer(...)`
6. `cv2.imdecode(...)`
7. the `frame is None` check

### Concepts you may not have used much

**A subprocess** lets Python run another program installed on the operating system. Here, Python asks `grim` to take the screenshot.

**stdout** is the program's normal output stream. With `capture_output=True`, Python stores it in `result.stdout` instead of printing it in the terminal.

**stderr** is the error stream. It often contains the reason a command failed.

**`check=True`** tells `subprocess.run()` to raise `subprocess.CalledProcessError` when the command exits with a non-zero status. It is not a variable you need to compare afterward.

**`np.frombuffer(data, dtype=np.uint8)`** views raw bytes as an array of unsigned 8-bit integers. PNG data is bytes; OpenCV's decoder accepts an array of bytes.

**`cv2.imdecode(...)`** decodes the encoded image bytes into a normal image array. The resulting frame is usually a NumPy array shaped like `(height, width, 3)` for a color image.

### Your first investigation

Temporarily inspect the monitor data returned by `get_monitors()`:

```python
print(get_monitors())
```

Run the existing capture test using the same command you normally use, for example:

```bash
python -m COMPUTER.tests.test_screen_capture
```

Compare the keys in the printed monitor dictionary with the keys used in `capture_screen()`.

**Repository issue to investigate:** the current code selects a monitor from `mss` and then accesses `selected_monitor["output"]` for the `grim -o` argument. The monitor dictionaries returned by `mss` commonly contain geometry such as `left`, `top`, `width`, and `height`; they do not necessarily contain a Wayland output name. Do not assume the key exists—verify the actual output on your laptop.

Write down:

- What keys does your monitor dictionary actually contain?
- Does the current code fail before or during the `grim` command?
- What exact exception appears?

Do not solve this by inventing an output name. First establish what data you really have.

---

# Task 2 — Make Linux capture reliable (35–45 minutes)

**File:** `COMPUTER/perception/screen_capture.py`  
**Function:** `capture_screen()`

For this first Linux-specific milestone, prefer a reliable full-desktop capture over pretending that an `mss` monitor dictionary contains Wayland output metadata.

`grim` can write an image to standard output when given `-` as its output destination. In its simplest form:

```bash
grim -
```

Python can run the same command and collect the PNG bytes. If you use this approach, understand the trade-off: it captures the whole visible Wayland desktop rather than selecting an individual output.

### Your implementation goals

Make the smallest reasonable changes so that `capture_screen()`:

- runs `grim` and captures its output;
- checks for command failure;
- refuses to decode empty output;
- decodes the PNG bytes into an OpenCV frame;
- raises a useful error if decoding fails;
- returns the frame, not the subprocess result.

Do not copy a complete replacement from somewhere. Use the existing code as your starting point.

### Useful Python patterns

A command can be run like this:

```python
result = subprocess.run(
    ["grim", "-"],
    capture_output=True,
    check=True
)
```

To check whether bytes exist:

```python
if not result.stdout:
    raise ValueError("Screenshot command returned no image data.")
```

To include the command's error details when handling a subprocess failure, Python provides `subprocess.CalledProcessError`. Its `stderr` attribute contains captured error output. Remember that `stderr` may be bytes, so you may need to decode it before placing it in a message.

You do not have to add custom exception handling if `check=True` already gives you enough information. The goal is useful diagnosis, not layers of unnecessary code.

### Validate the result

Run:

```bash
python -m COMPUTER.tests.test_screen_capture
```

A successful capture should produce a frame with properties similar to:

```text
Frame type: <class 'numpy.ndarray'>
Frame shape: (1080, 1920, 3)
Frame dtype: uint8
Minimum pixel value: 0
Maximum pixel value: 255
```

Your dimensions may differ. A completely black screen can legitimately have a maximum of `0`, so check the actual screenshot visually as well if your test displays or saves it. The key checks are that the frame is not `None`, has a sensible shape, and contains decoded image data.

### Failure experiments

Only do these after a successful capture:

1. Temporarily run a deliberately invalid command name in a small scratch experiment—not in the permanent capture function. Observe the exception.
2. Temporarily pass empty bytes to `cv2.imdecode()` in a scratch experiment. Observe the result.
3. Explain the difference between a command failure and a decode failure.

Restore your real capture command after each experiment.

---

# Task 3 — Connect capture to image analysis (25–30 minutes)

Open:

`COMPUTER/perception/image_analyzer.py`

The analyzer currently expects a three-channel BGR image. It calculates:

- image dimensions using `frame.shape`;
- the data type using `frame.dtype`;
- brightness using a grayscale conversion and `np.mean`;
- average blue, green, and red channel values;
- the strongest average channel and its corresponding color name(s).

### Concepts

**Array shape:** for a typical color frame, `frame.shape` is `(height, width, channels)`. NumPy and OpenCV use height before width.

**BGR versus RGB:** OpenCV conventionally stores color channels as Blue, Green, Red. This is why the code uses channel indexes `0`, `1`, and `2` in that order.

**Mean:** `np.mean()` calculates the arithmetic average. For a grayscale image, it gives one average brightness value. For one color channel, it gives the average intensity of that channel.

### Your task

Find the test or calling code that receives the frame. Make sure the captured frame is passed into `analyze_image(frame)` and that the returned dictionary is printed in a readable way.

Use this small display pattern if helpful:

```python
analysis = analyze_image(frame)

for key, value in analysis.items():
    print(f"{key}: {value}")
```

Expected output structure (your values will vary):

```text
size: (1080, 1920, 3)
data_type: uint8
color: 3
brightness: 80.4
lighting: Dark
blue_channel: 74.2
green_channel: 81.1
red_channel: 86.7
dominant_intensity: 86.7
dominant_color: ['Red']
```

The sample numbers are illustrative, not a target. A different screen image should produce different averages and may produce a different lighting label or dominant color.

### Think like an engineer

The current analyzer uses `frame[:, :, 0]`, `frame[:, :, 1]`, and `frame[:, :, 2]`. What happens if it receives a grayscale array with only two dimensions?

Do not change this behavior yet unless you have extra time. Write down the exception you expect and why. This is a good candidate for a later robustness improvement.

---

# Task 4 — Strengthen the output contract (25–30 minutes)

Open:

`COMPUTER/perception/validation.py`

The current validator checks that:

- the value is a dictionary;
- all required keys are present.

This is an **output contract**: it defines the minimum structure another part of the program can rely on.

### Set difference example

```python
required = {"name", "age", "email"}
provided = {"name", "age"}

missing = required - provided
print(missing)
```

Expected output:

```text
{'email'}
```

The `-` operation on sets returns items that are in the left set but not the right set. In your validator, that means required keys that are missing from the analyzer result.

### Your task

Use the existing `validate_image_analysis()` function and answer these questions:

1. What should happen if `analysis` is a list instead of a dictionary?
2. What should happen if one required key is missing?
3. What should happen if every required key exists, but `brightness` is the string `"bright"` instead of a number?
4. Does the current validator catch all three cases?

Then improve the validator so it catches at least one incorrect value type in addition to missing keys. Start with `brightness`: it should be a numeric value. Be careful: in Python, `bool` is a subclass of `int`, so decide whether `True` should count as a valid brightness value. For this project, it should not.

Useful pattern:

```python
isinstance(value, (int, float))
```

This accepts integers and floats. If you want to exclude booleans, add an explicit boolean check.

### Expected behavior

Use small dictionaries in a scratch test or your existing test file. The exact error wording is your choice, but behavior should be equivalent to:

| Input | Expected result |
|---|---|
| A non-dictionary value | Raise `TypeError` |
| Dictionary missing `brightness` | Raise an error describing the missing key |
| `brightness` is `"bright"` | Raise an error describing the invalid type |
| Valid dictionary with numeric brightness | Return `True` |

Do not spend the whole flight building a giant validation framework. One well-understood type check is enough for this session.

---

# Task 5 — Review and checkpoint (10–15 minutes)

Run the relevant commands from the repository root:

```bash
python -m COMPUTER.tests.test_screen_capture
git diff --check
git status --short
git diff
```

`git diff --check` looks for whitespace errors. `git diff` lets you review exactly what changed.

If the work is in a good state, commit it:

```bash
git add COMPUTER/perception/screen_capture.py COMPUTER/perception/validation.py
git commit -m "Improve Linux screen capture and image validation"
```

Only include files you actually changed and intend to commit. If you changed a test or another file, add it explicitly.

Do not push while offline. A local commit is enough; push when you have internet.

## Progress report to send me

When you get Wi-Fi, send:

1. The output of `git status --short` and `git log -1 --oneline`.
2. Your updated `screen_capture.py`.
3. Your updated `validation.py`.
4. The successful capture output—or the full traceback if it failed.
5. Your answers to the grayscale-image questions and the three validator questions.

If you cannot finish, send the last working state and the exact error. Do not hide or “fix” an error just to make the report look complete.

---

## If you finish early

Do this only after Tasks 1–5 are working:

**Mini-exercise: explain your data flow.** Without looking at the code, write one sentence for each transition:

`grim` → subprocess result → PNG bytes → NumPy byte array → OpenCV frame → analyzer dictionary → validator

Then check your explanation against the code. If you can explain each transition clearly, you understand this part of the system rather than merely having made it run.

**Save for the return-flight workbook:** tokenizer validation, safe vocabulary-file paths, `encode()`/`decode()` edge cases, and connecting modules cleanly. We will base that next workbook on the code you actually finish here.
