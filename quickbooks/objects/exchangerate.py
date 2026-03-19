from quickbooks.mixins import ListMixin, UpdateNoIdMixin, FromJsonMixin
from .base import CustomField, QuickbooksBaseObject


class ExchangeRateMetaData(FromJsonMixin):
    def __init__(self):
        self.LastUpdatedTime = ""


class ExchangeRate(QuickbooksBaseObject, ListMixin, UpdateNoIdMixin):
    """
    QBO definition: Applicable only for those companies that enable multicurrency,
    the exchangerate resource provides the ability to query and set exchange rates available to the
    QuickBooks Online company. This entity works in combination with the companycurrency entity
    and the Currency Center in the QuickBooks Online UI to manage exchange rates for the company.
    """
    class_dict = {'MetaData': ExchangeRateMetaData, 'CustomField': CustomField}
    qbo_object_name = 'ExchangeRate'

    def __str__(self):
        """TODO: Implement this function"""
        return "ExchangeRate: {0}".format(self.Id)

    def __init__(self):
        """TODO: Implement this function"""
        super(ExchangeRate, self).__init__()
        self.Id = ""
        self.SyncToken = ""
        self.CurrencyCode = ""
        self.ExchangeRate = ""
        self.AsOfDate = ""
        self.MetaData = ExchangeRateMetaData()
        self.CustomField = []
