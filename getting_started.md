---
title: Getting Started with Python
short_title: Getting Started
---

The lectures go from theory to the computer every week, so you need a working Python setup from day one. There are two ways to run the notebooks:

| | **Google Colab** | **Your own computer** |
|---|---|---|
| Setup time | none | about 20 minutes, once |
| Needs | a Google account and a browser | Mac or Windows laptop |
| Good for | the first week, a borrowed machine, a quick look | the problem sets and your own research |

**Do the local install in the first week.** Colab is a fallback. You will need a local setup for your own research anyway, and now is the cheapest time to get it working.

## Option A: Google Colab (no install)

1. Open a lecture page on this site and click **Open in Colab**, or download the `.ipynb` file (download button at the top of each notebook page) and upload it at [colab.research.google.com](https://colab.research.google.com) under **File → Upload notebook**.
2. Sign in with a Google account.
3. Run cells with **Shift+Enter**. The first run takes a few seconds while Colab starts a machine.

Things to know about Colab:

- numpy, scipy, matplotlib and pandas are already installed. If a notebook needs something else, run `!pip install <package>` in a cell.
- **Your changes are not saved to this site.** Use **File → Save a copy in Drive** before you edit, or your work disappears when the session ends.
- Sessions time out after a period of inactivity, and long loops can be slow. This is the main reason to install locally.

## Option B: Install on your own computer (recommended)

You will install three things: **Miniforge** (Python and the conda package manager), **VS Code** (the editor), and the **econ204 environment** (the specific packages this course uses).

### Step 1: Install Miniforge

Miniforge is a free, minimal Python distribution that installs packages from conda-forge. If you already have Anaconda or Miniconda and it works, you can skip to Step 3. If you would rather not use Terminal for the install, you can instead download the graphical [Anaconda Distribution](https://www.anaconda.com/download) installer, run it with the default options, and then skip to Step 2; Step 3 works the same way with Anaconda. On Windows, use **Anaconda Prompt** wherever this page says Miniforge Prompt.

**Mac.** Open **Terminal** (Applications → Utilities) and run these two lines:

```bash
curl -L -O "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"
bash Miniforge3-$(uname)-$(uname -m).sh
```

Press Enter to page through the license, type `yes` to accept, accept the default location, and type `yes` when it asks whether to initialize conda. Then **quit Terminal completely and open it again.**

**Windows.** Go to the [Miniforge releases page](https://github.com/conda-forge/miniforge/releases/latest), download `Miniforge3-Windows-x86_64.exe`, and run it with the default options ("Just Me"). Afterwards, open **Miniforge Prompt** from the Start menu. On Windows, type all the commands below in Miniforge Prompt, not in the regular Command Prompt.

**Check that it worked.** Your prompt should now start with `(base)`. Run:

```bash
conda --version
```

It should print a version number.

### Step 2: Install VS Code

1. Download and install VS Code from [code.visualstudio.com](https://code.visualstudio.com).
2. Open VS Code, click the **Extensions** icon in the left sidebar (four small squares), and install **Python** and **Jupyter**, both published by Microsoft.

### Step 3: Create the course environment

An *environment* is a self-contained set of packages. Using one for the course means everyone has the same versions, and nothing you install later for other work can break it.

1. Download the course environment file: [environment.yml](https://raw.githubusercontent.com/p-rupert/econ204_book/main/environment.yml). In the browser, use **File → Save Page As** and save it as `environment.yml` (not `environment.yml.txt`).
2. In Terminal (Mac) or Miniforge Prompt (Windows), go to the folder where you saved it, for example:

   ```bash
   cd ~/Downloads
   ```

3. Create the environment. This downloads the packages and takes a few minutes:

   ```bash
   conda env create -f environment.yml
   ```

4. Turn it on:

   ```bash
   conda activate econ204
   ```

   Your prompt should change from `(base)` to `(econ204)`. You need to run `conda activate econ204` each time you open a new terminal for course work.

### Step 4: Make a course folder and test everything

1. Make a folder for the course, for example `econ204` in your Documents folder, and put the downloaded notebooks there.
2. In VS Code, use **File → Open Folder** and open that folder.
3. Create a new file called `test.ipynb` (or open any lecture notebook).
4. Click **Select Kernel** in the top-right corner of the notebook, choose **Python Environments**, and pick **econ204**. If it is not listed, see Troubleshooting below.
5. Paste this into a cell and press **Shift+Enter**:

   ```python
   import sys
   import numpy as np
   import scipy
   import matplotlib.pyplot as plt

   print(sys.version)
   print("numpy", np.__version__, "| scipy", scipy.__version__)

   k = np.linspace(0.01, 1, 200)
   plt.plot(k, k**0.3, label=r"$f(k) = k^{0.3}$")
   plt.plot(k, k, "--", label="45° line")
   plt.legend()
   plt.show()
   ```

If you see version numbers and a plot, you are done.

**Prefer the browser?** With the environment active, `jupyter lab` in the terminal opens JupyterLab in your browser instead of VS Code. Both work; VS Code is better once you start writing `.py` files.

## Working with the notebooks each week

- Download each week's notebook into your course folder **before** lecture, and run it top to bottom once (**Run All**) to check it works.
- Keep your own copy for notes and experiments. If you want a clean version later, download it again under a new name.
- If a notebook acts strangely after you have run cells out of order, use **Restart** and then **Run All**. Running cells out of order is the most common source of confusing errors.

## Troubleshooting

**`conda: command not found` (Mac).** You did not restart Terminal after installing, or you answered "no" to initializing conda. Close Terminal and open it again. If that does not work, run `~/miniforge3/bin/conda init zsh`, then restart Terminal.

**`'conda' is not recognized` (Windows).** You are in the regular Command Prompt or PowerShell. Use **Miniforge Prompt** from the Start menu.

**econ204 is not in VS Code's kernel list.** Close VS Code completely and reopen it after creating the environment. If it is still missing, open the Command Palette (**Cmd+Shift+P** on Mac, **Ctrl+Shift+P** on Windows), run **Python: Select Interpreter**, and choose the one with `econ204` in its path.

**`ModuleNotFoundError: No module named ...`.** The notebook is running in the wrong environment. Check the kernel name in the top-right corner of the notebook; it should say econ204.

**I need a package that is not in the environment.** Activate the environment and install it with `conda install -c conda-forge <package>`.

**The environment file was updated.** Download the new `environment.yml` and run:

```bash
conda env update -f environment.yml --prune
```

**Starting over.** If things are badly broken, remove the environment and create it again:

```bash
conda deactivate
conda env remove -n econ204
conda env create -f environment.yml
```

Still stuck? Bring your laptop to the first section or to office hours, with a screenshot of the error.
