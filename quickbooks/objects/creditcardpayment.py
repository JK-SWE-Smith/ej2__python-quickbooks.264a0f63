from .base import QuickbooksBaseObject


class CreditChargeInfo(QuickbooksBaseObject):
    class_dict = {}

    def __init__(self):
        super(CreditChargeInfo, self).__init__()

        self.Number = ""
        self.Type = ""
        self.PostDate = ""
        self.TxnMode = ""
        self.TxnType = ""


class CreditChargeResponse(QuickbooksBaseObject):
    def __init__(self):
        super(CreditChargeResponse, self).__init__()

        self.CCTransId = ""
        self.AuthCode = ""
        self.TxnAuthorizationTime = ""
        self.Status = ""


class CreditCardPayment(QuickbooksBaseObject):
    class_dict = {
        "CreditChargeInfo": CreditChargeInfo,
        "CreditChargeResponse": CreditChargeResponse
    }

    def __init__(self):
        super(CreditCardPayment, self).__init__()
        self.CreditChargeInfo = None
        self.CreditChargeResponse = None
