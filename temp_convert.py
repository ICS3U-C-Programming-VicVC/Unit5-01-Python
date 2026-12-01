#!/usr/bin/env python3
# Created By: Victor Victor-Calixte
# Date: 12/01/26
# This file converts celcius to fahrenheit

import constants


def celcius_to_fahreheit():

    # Getting the temperature in celcius from the user
    temp_c = float(input(constants.INPT_MSG))

    # Converting the given temperature to fahrenheit
    temp_f = (9 / 5) * temp_c + 32

    # Displaying back to the user the converted temperature
    print(constants.OUT_MSG.format(temp_c, temp_f))


def main():
    # Calling the converter function
    celcius_to_fahreheit()


if __name__ == "__main__":
    main()
