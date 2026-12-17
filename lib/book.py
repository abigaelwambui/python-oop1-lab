#!/usr/bin/env python3

class Book:
    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
            
        if self.page_count is not int:
            print("page_count must be an integer")

        return int(self.page_count)

    def turn_page(self):
        return print("Flipping the page...wow, you read fast!")

    



    

    
        