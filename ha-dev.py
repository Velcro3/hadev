#!/usr/bin/env python3
import argparse # Used to read user arguments
import requests # REST api usage
import json # Configa
import logging # Logs
import sys
parser = argparse.ArgumentParser(description="Home Assistant device controller")
subparsers = parser.add_subparsers(dest="instruction")
info_parser = subparsers.add_parser("info", help="Show entity info")
info_parser.add_argument()
args = parser.parse_args()
