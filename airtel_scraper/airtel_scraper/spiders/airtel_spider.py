import os
from random import randint

from airtel_scraper.items import RechargeItem

import scrapy
from scrapy_playwright.page import PageMethod
from dotenv import load_dotenv


class AirtelSpiderSpider(scrapy.Spider):
    name = "airtel_spider"

    def start_requests(self):

        yield scrapy.Request(
            "https://www.airtel.in/recharge/prepaid",
            meta=dict(
                playwright=True,
                playwright_include_page=True,
                playwright_page_methods=[
                    PageMethod(
                        "wait_for_selector", "#mobileNumberInput", timeout=300000
                    ),
                    PageMethod(
                        "fill", selector="#mobileNumberInput", value="8899234654"
                    ),
                    PageMethod(
                        "run_and_wait_for_navigation",
                        PageMethod("press", "#mobileNumberInput", "Enter"),
                    ),
                    PageMethod(
                        "wait_for_selector", "div#tabsScrollableContentContainer"
                    ),
                ],
            ),
            callback=self.parse,
        )

    def parse(self, response):
        pack_cards = response.css("div.wt-row.pack-card-container")
        for card in pack_cards:
            recharge_item = RechargeItem()
            card_columns = card.css("label.wt-typography.benefit-title")
            recharge_item["price"] = card_columns[0].css("::text").get().strip() if len(card_columns) > 0 else ""
            recharge_item["data"] = card_columns[1].css("::text").get().strip() if len(card_columns) > 1 else ""
            recharge_item["validity"] = card_columns[2].css("::text").get().strip() if len(card_columns) > 2 else ""
            recharge_item["benefits"] = (
                card.css("label.wt-typography.benefit-name::text")
                .get(default="")
                .strip()
            )
            yield recharge_item
