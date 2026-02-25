# Instructions Manual

To get this tool up and running on your machine it will take a little bit of technical skills, but you (the reader) are obviously familiar with GitHub so this should be managable.

## 🐍 Installing python `v1.0.0 `

If you haven't got python already on your computer, you need to install it to use this application, at least in version `v1.0.0`. Go to their webpage for the installation guidelines: [python.org](https://www.python.org/downloads/).

It also helps if you know some basics on how to install libraries to a virtual environment since that is the recomended approach. **More on this bellow**

## Cloning Repo

Clone this repo to a folder on your local machine. Navigate to your choosen folder and then run:

``` bash
git clone https://github.com/Tomas-ros/screen-echo.git
```

## 🦙 Installing Ollama

Ollama is used for running the AI models and also for pulling the AI model to your machine. You can look on their website, [ollama.com](https://ollama.com/download), for the installation guide. 

If you're on windows you can otherwise use the following command in Windows PowerShell:

```bash
irm https://ollama.com/install.ps1 | iex
```
## 🌐 Pull Model

You then need to install the AI model which is done with ollama from the command line. Run the following command to download the correct model for this tool:

```bash
ollama pull moondream
```

## 🚀 Startup

### Python

Before using this tool, you need to navigate to the cloned repo that is now on your local machine. Then you need to create a virtual environment for your python interpreter (not absolutely necessary but recommended). You can do that with:

```bash
python -m venv <environment_name>
```
The `<environment_name>` can be anything you want but it's good practice to name it something like `venv` or `.venv`.

Now with your virtual environment created you should activate it with the command:

```bash
<environment_name>\Scripts\activate
```

Now, with the virtual environment activated you should install all the necessary dependencies. You do that with the command

```bash
pip install -r requirements.txt
```

while in the root directory for this program. 

### Auto start

You should now have everything you need to use this tool. The last step is to make sure this tool starts running when you boot up your computer. There are a number of ways to do this and it will differ based on your operating system. For Windows the suggested approach is to create a `.bat` file with the following content:

```bash
@ECHO OFF
cd C:\<path>\<to>\screen-echo
start /min <environment_name>\Scripts\pythonw.exe main.py
```

You will of course change the name of the path and the environment name to what it is on your computer.

Then press `Win + R` and type `shell:startup`. This will take you to a directory of programs that the computer runs on startup. Add your `.bat` file here.

**Now you should be all set!**

## 🔗 Resources

[https://ollama.com/](https://ollama.com/)

[https://www.w3schools.com/python/python_virtualenv.asp](https://www.w3schools.com/python/python_virtualenv.asp)


