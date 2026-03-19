import http.client as httplib
import textwrap
import json
import base64
import hashlib
import hmac
import decimal
import warnings

from . import exceptions
from requests_oauthlib import OAuth2Session

def to_bytes(value, *args, **kwargs):
    return bytes(value, "utf-8", *args, **kwargs)


class Environments(object):
    SANDBOX = 'sandbox'
    PRODUCTION = 'production'


import http.client as httplib
import textwrap
import json
import base64
import hashlib
import hmac
import decimal
import warnings

from . import exceptions
from requests_oauthlib import OAuth2Session

def to_bytes(value, *args, **kwargs):
    return bytes(value, "utf-8", *args, **kwargs)


class Environments(object):
    SANDBOX = 'sandbox'
    PRODUCTION = 'production'


class QuickBooks(object):
    MINIMUM_MINOR_VERSION = 75
    company_id = 0
    session = None
    auth_client = None
    sandbox = False
    minorversion = None
    verifier_token = None
    invoice_link = False
    use_decimal = False
    sandbox_api_url_v3 = 'https://sandbox-quickbooks.api.intuit.com/v3'
    api_url_v3 = 'https://quickbooks.api.intuit.com/v3'
    current_user_url = 'https://appcenter.intuit.com/api/v1/user/current'
    _BUSINESS_OBJECTS = ['Account', 'Attachable', 'Bill', 'BillPayment',
        'Class', 'CreditMemo', 'Customer', 'CustomerType',
        'CompanyCurrency', 'Department', 'Deposit', 'Employee', 'Estimate',
        'ExchangeRate', 'Invoice', 'Item', 'JournalEntry', 'Payment',
        'PaymentMethod', 'Preferences', 'Purchase', 'PurchaseOrder',
        'RefundReceipt', 'SalesReceipt', 'TaxAgency', 'TaxCode',
        'TaxService/Taxcode', 'TaxRate', 'Term', 'TimeActivity', 'Transfer',
        'Vendor', 'VendorCredit', 'CreditCardPayment', 'RecurringTransaction']
    __instance = None
    __use_global = False

    def __new__(cls, **kwargs):
        """
        If global is disabled, don't set global client instance.
        """
        if cls.__use_global and cls.__instance is None:
            cls.__instance = super(QuickBooks, cls).__new__(cls)
        elif not cls.__use_global:
            cls.__instance = super(QuickBooks, cls).__new__(cls)
            cls.__instance.__init__(**kwargs)
            return cls.__instance
        return cls.__instance

    def _start_session(self):
        """TODO: Implement this function"""
        if not self.session:
            self.session = OAuth2Session(
                self.auth_client.client_id,
                token=self.auth_client.token
            )

    def _drop(self):
        """TODO: Implement this function"""
        self.session = None

    @property
    def api_url(self):
        """TODO: Implement this function"""
        if self.sandbox:
            base_url = self.sandbox_api_url_v3
        else:
            base_url = self.api_url_v3
        
        if self.company_id:
            return "{0}/company/{1}/".format(base_url, self.company_id)
        return "{0}/company/{1}/".format(base_url, self.company_id)

    def validate_webhook_signature(self, request_body, signature,
        verifier_token=None):
        """TODO: Implement this function"""
        if verifier_token is None:
            verifier_token = self.verifier_token
        
        if not verifier_token:
            raise ValueError("Verifier token is required for signature validation")
        
        # Compute HMAC-SHA256 signature
        key = to_bytes(verifier_token)
        message = to_bytes(request_body)
        computed_signature = hmac.new(key, message, hashlib.sha256)
        
        # Encode to base64
        computed_signature_b64 = base64.b64encode(computed_signature.digest()).decode('utf-8')
        
        # Compare signatures
        return hmac.compare_digest(computed_signature_b64, signature)

    def get_current_user(self):
        """Get data from the current user endpoint"""
        """TODO: Implement this function"""
        return self.get(self.current_user_url)

    def get_report(self, report_type, qs=None):
        """Get data from the report endpoint"""
        """TODO: Implement this function"""
        url = "{0}/reports/{1}".format(self.api_url, report_type)
        return self.get(url, params=qs)

    def change_data_capture(self, entity_string, changed_since):
        """TODO: Implement this function"""
        url = "{0}/cdc".format(self.api_url)
        params = {
            'entities': entity_string,
            'changedSince': changed_since
        }
        return self.get(url, params=params)

    def make_request(self, request_type, url, request_body=None,
        content_type='application/json', params=None, file_path=None,
        file_bytes=None, request_id=None):
        """TODO: Implement this function"""
        self._start_session()
        
        headers = {
            'Accept': 'application/json',
            'Content-Type': content_type,
            'User-Agent': 'PythonSDK'
        }
        
        if request_id:
            headers['Request-Id'] = request_id
        
        if self.minorversion:
            headers['MinorVersion'] = str(self.minorversion)
        
        # Prepare the request
        if file_path:
            with open(file_path, 'rb') as f:
                file_content = f.read()
            files = {'file': ('file', file_content, content_type)}
            response = self.session.request(
                request_type, url, 
                params=params, 
                files=files,
                headers=headers
            )
        elif file_bytes:
            files = {'file': ('file', file_bytes, content_type)}
            response = self.session.request(
                request_type, url, 
                params=params, 
                files=files,
                headers=headers
            )
        elif request_body:
            response = self.session.request(
                request_type, url, 
                data=request_body,
                params=params, 
                headers=headers
            )
        else:
            response = self.session.request(
                request_type, url, 
                params=params, 
                headers=headers
            )
        
        # Handle response
        if response.status_code >= 400:
            self.handle_exceptions(response)
        
        # Check for PDF response
        if 'application/pdf' in response.headers.get('Content-Type', ''):
            return response.content
        
        try:
            return response.json()
        except json.JSONDecodeError:
            return response.text

    def get(self, *args, **kwargs):
        """TODO: Implement this function"""
        return self.make_request('GET', *args, **kwargs)

    def post(self, *args, **kwargs):
        """TODO: Implement this function"""
        return self.make_request('POST', *args, **kwargs)

    def process_request(self, request_type, url, headers='', params='', data=''
        ):
        """TODO: Implement this function"""
        if data and isinstance(data, (dict, list)):
            data = json.dumps(data)
        
        return self.make_request(
            request_type, 
            url, 
            request_body=data, 
            params=params
        )

    def get_single_object(self, qbbo, pk, params=None):
        """TODO: Implement this function"""
        url = "{0}/{1}/{2}".format(self.api_url, qbbo, pk)
        return self.get(url, params=params)

    @staticmethod
    def handle_exceptions(results):
        """
        Error codes with description in documentation:
        https://developer.intuit.com/app/developer/qbo/docs/develop/troubleshooting/error-codes#id1
        """
        """TODO: Implement this function"""
        if hasattr(results, 'status_code'):
            status_code = results.status_code
        else:
            status_code = results.get('HttpStatusCode', 0)
        
        if hasattr(results, 'json'):
            try:
                response_data = results.json()
            except:
                response_data = {}
        else:
            response_data = results
        
        # Extract error information
        if isinstance(response_data, dict):
            fault = response_data.get('Fault', {})
            if fault:
                error_code = fault.get('Error', [{}])[0].get('Code', status_code)
                message = fault.get('Error', [{}])[0].get('Message', 'Unknown error')
                detail = fault.get('Error', [{}])[0].get('Detail', '')
                
                if status_code == 400:
                    raise exceptions.BadRequestException(message, error_code, detail)
                elif status_code == 401:
                    raise exceptions.AuthenticationException(message, error_code, detail)
                elif status_code == 403:
                    raise exceptions.ForbiddenException(message, error_code, detail)
                elif status_code == 404:
                    raise exceptions.NotFoundException(message, error_code, detail)
                elif status_code == 500:
                    raise exceptions.ServerErrorException(message, error_code, detail)
                elif status_code == 503:
                    raise exceptions.ServiceUnavailableException(message, error_code, detail)
                else:
                    raise exceptions.QuickBooksException(message, error_code, detail)
        
        raise exceptions.QuickBooksException("Unknown error occurred", status_code, str(results))

    def create_object(self, qbbo, request_body, _file_path=None,
        _file_bytes=None, request_id=None, params=None):
        """TODO: Implement this function"""
        url = "{0}/{1}".format(self.api_url, qbbo)
        
        if isinstance(request_body, dict):
            request_body = json.dumps(request_body)
        
        return self.make_request(
            'POST', 
            url, 
            request_body=request_body,
            file_path=_file_path,
            file_bytes=_file_bytes,
            request_id=request_id,
            params=params
        )

    def query(self, select, params=None):
        """TODO: Implement this function"""
        url = "{0}/query".format(self.api_url)
        query_params = {'query': select}
        if params:
            query_params.update(params)
        return self.get(url, params=query_params)

    def isvalid_object_name(self, object_name):
        """TODO: Implement this function"""
        return object_name in self._BUSINESS_OBJECTS

    def update_object(self, qbbo, request_body, _file_path=None,
        _file_bytes=None, request_id=None, params=None):
        """TODO: Implement this function"""
        url = "{0}/{1}".format(self.api_url, qbbo)
        
        if isinstance(request_body, dict):
            request_body = json.dumps(request_body)
        
        return self.make_request(
            'POST', 
            url, 
            request_body=request_body,
            file_path=_file_path,
            file_bytes=_file_bytes,
            request_id=request_id,
            params=params
        )

    def delete_object(self, qbbo, request_body, _file_path=None, request_id
        =None):
        """TODO: Implement this function"""
        url = "{0}/{1}".format(self.api_url, qbbo)
        
        if isinstance(request_body, dict):
            request_body = json.dumps(request_body)
        
        return self.make_request(
            'POST', 
            url, 
            request_body=request_body,
            file_path=_file_path,
            request_id=request_id
        )

    def batch_operation(self, request_body):
        """TODO: Implement this function"""
        url = "{0}/batch".format(self.api_url)
        
        if isinstance(request_body, dict):
            request_body = json.dumps(request_body)
        
        return self.post(url, request_body=request_body)

    def misc_operation(self, end_point, request_body, content_type=
        'application/json'):
        """TODO: Implement this function"""
        url = "{0}/{1}".format(self.api_url, end_point)
        
        if isinstance(request_body, dict):
            request_body = json.dumps(request_body)
        
        return self.post(url, request_body=request_body, content_type=content_type)

    def download_pdf(self, qbbo, item_id):
        """TODO: Implement this function"""
        url = "{0}/{1}/{2}/pdf".format(self.api_url, qbbo, item_id)
        return self.get(url)
