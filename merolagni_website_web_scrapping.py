#making a nepse automation 

from bs4 import BeautifulSoup
import requests 
while True:

    stock =input("Enter the name of stocks :")

    if stock == "q":
        quit()


    url = requests.get(f"https://www.merolagani.com/CompanyDetail.aspx?symbol={stock}")

    soup = BeautifulSoup(url.content,"html.parser")

    #ltp  of the stocks 
    tag = soup.find_all("td",class_ = "")
    ltp = str(tag[1].get_text())
    print(f"LTP = {ltp.strip()}")


    # PE of the stocks
    tag = soup.find_all("td",class_ = "")
    pe = str(tag[9].get_text())
    print(f"PE = {pe.strip()}")



    #eps of the stocks 
    tag = soup.find_all("td",class_ = "")
    eps = str(tag[8].get_text()).splitlines()[1]
    print(f"EPS = {eps.strip()}")

    #book value  of the stocks 
    tag = soup.find_all("td",class_ = "")
    book_value = str(tag[10].get_text())
    print(f"bookvalue = {book_value.strip()}")







