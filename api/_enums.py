from enum import Enum


class ResponseFormat(str, Enum):
    json = "json"
    csv = "csv"