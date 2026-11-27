import streamlit as b
b.caption("BNS")
on=b.toggle('citnc')
if on:
    b.write("Welcome to citnc")
a=b.text_input("Enter your Department:")
b.write("YOU ENTERED:",a)
c=b.text_input("Enter your USN:")
b.write("YOU ENTERED:",c)
d=b.button("citnc joining button")
if d:
    b.write("You successfully joined our campus")
b.caption("Portfolio of Gagan")
l=b.button("Gagan button")
if l:
    b.write("HI GAGAN YOU ARE GAY")

