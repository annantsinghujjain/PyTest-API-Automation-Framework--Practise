'''

Author name : Annant Singh
Objective : create and verify POST request
TC#1- Verify status code
TC#2- Verify the headers
TC#3- Verify the body> booking id
TC#4 - Verify the JSON schema is valid
'''
from http.client import responses

'''
# payload
# Base URL
# Verify

'''
import pytest
import requests
from src.constants.apiconstant import base_url,url_create_booking
from src.helpers.apiwrapper import post_request
from src.helpers.payloadmanager import payload_create_booking
from src.helpers.utils import common_headers
from src.helpers.common_verifications import verify_http_code,verify_key

class TestIntegration(object):
    def test_create_booking_tc1(self):
        response = post_request(url_create_booking(),headers=common_headers(),auth=None,payload=payload_create_booking(),in_json=False)
        verify_http_code(response,200)
        verify_key(response.json()["bookingid"])



'''
    def test_create_booking_tc2(self):
        assert True==False

    def test_create_booking_tc3(self):
        assert True==True
'''

