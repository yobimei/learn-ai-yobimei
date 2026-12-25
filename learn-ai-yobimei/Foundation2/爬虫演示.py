from bs4 import BeautifulSoup
import requests
from selenium import webdriver

content=requests.get("https://www.example.com/").text
soup=BeautifulSoup(content,"html.parser")
