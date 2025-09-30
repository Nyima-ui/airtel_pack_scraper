# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class AirtelScraperItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    pass


class RechargeItem(scrapy.Item):
    price = scrapy.Field()
    data = scrapy.Field()
    validity = scrapy.Field()
    benefits = scrapy.Field()
