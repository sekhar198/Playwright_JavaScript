{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyN6RiIirYDFAEz1ONkH/gMJ",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/sekhar198/Playwright_JavaScript/blob/main/mynewcode.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "markdown",
      "source": [
        "# Hello Chandra\n"
      ],
      "metadata": {
        "id": "8LT79y9n7xQt"
      }
    },
    {
      "cell_type": "code",
      "source": [
        "def is_palindrome(s):\n",
        "    print(\"Code is executing\")\n",
        "    s = s.replace(\" \", \"\").lower()\n",
        "    print(\"Cleaned string:\", s)\n",
        "    return s == s[::-1]\n",
        "\n",
        "result = is_palindrome(\"racecar\")\n",
        "print(result)\n",
        "\n",
        "if result:\n",
        "    print(\"It is palindrome\")\n",
        "else:\n",
        "    print(\"It is not palindrome\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "mFkcUTj18G8W",
        "outputId": "f9357c47-5672-4646-e298-c17b1433bac7"
      },
      "execution_count": 10,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Code is executing\n",
            "Cleaned string: racecar\n",
            "True\n",
            "It is palindrome\n"
          ]
        }
      ]
    }
  ]
}