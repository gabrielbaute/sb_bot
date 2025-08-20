import pytz
from datetime import datetime
from logging import Formatter

class LocalTimeFormatter(Formatter):
    """Formatter que convierte timestamps a la zona horaria local."""
    def __init__(self, fmt=None, datefmt=None, tz='UTC'):
        super().__init__(fmt=fmt, datefmt=datefmt)
        self.local_tz = pytz.timezone(tz)

    def formatTime(self, record, datefmt=None):
        utc_dt = datetime.utcfromtimestamp(record.created).replace(tzinfo=pytz.utc)
        local_dt = utc_dt.astimezone(self.local_tz)
        return local_dt.strftime(datefmt or "%Y-%m-%d %H:%M:%S")
