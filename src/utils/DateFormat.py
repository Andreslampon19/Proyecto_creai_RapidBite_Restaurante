from datetime import datetime

class DateFormat:

    @staticmethod
    def convert(date):
        if isinstance(date, datetime):
            return date.strftime("%Y-%m-%d")
        return date
