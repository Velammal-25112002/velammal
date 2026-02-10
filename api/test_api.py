"""
End-to-end API tests for OrangeHRM Admin module using UI-authenticated session.
"""

from playwright.sync_api import Playwright
from resources.config import ConfigReader
from utils.api_utils import ApiUtils
import uuid

# ------------------------------ Configuration -------------------------------
base_url = ConfigReader.get('orangehrm', 'base_url')
employment_status_api = ConfigReader.get('orangehrm', 'employment_status_api').format(base_url=base_url)
job_categories_api = ConfigReader.get('orangehrm', 'job_categories_api').format(base_url=base_url)
pay_grade_api = ConfigReader.get('orangehrm', 'pay_grade_api').format(base_url=base_url)
job_title_api = ConfigReader.get('orangehrm', 'job_title_api').format(base_url=base_url)
organization_api = ConfigReader.get('orangehrm', 'organization_api').format(base_url=base_url)

# -------------------------- Helper ------------------------------------------
def api_context(playwright: Playwright, cookie: str):
    """Return authenticated API request context using OrangeHRM session cookie."""
    return playwright.request.new_context(
        extra_http_headers={
            'Cookie': f'orangehrm={cookie}',
            'Content-Type': 'application/json'
        }
    )

def generate_unique_name(base_name: str):
    """Return a unique name by appending a short UUID."""
    return f'{base_name} {uuid.uuid4().hex[:6]}'

# ------------------------------ API Tests -------------------------------------

def test_create_employment_status(playwright, orangehrm_session_cookie):
    request = api_context(playwright, orangehrm_session_cookie)
    payload = {'name': generate_unique_name('Grade')}
    response = ApiUtils.post(request, employment_status_api, payload=payload)
    assert response.status == 200, f'Failed: {response.status} {response.text()}'
    request.dispose()

def test_create_job_category(playwright, orangehrm_session_cookie):
    request = api_context(playwright, orangehrm_session_cookie)
    payload = {'name': generate_unique_name('Assistant Manager')}
    response = ApiUtils.post(request, job_categories_api, payload=payload)
    assert response.status == 200, f'Failed: {response.status} {response.text()}'
    request.dispose()

def test_create_pay_grade(playwright, orangehrm_session_cookie):
    request = api_context(playwright, orangehrm_session_cookie)
    payload = {'name': generate_unique_name('PayGrade')}
    response = ApiUtils.post(request, pay_grade_api, payload=payload)
    assert response.status == 200, f'Failed: {response.status} {response.text()}'
    request.dispose()

def test_create_job_title(playwright, orangehrm_session_cookie):
    request = api_context(playwright, orangehrm_session_cookie)
    payload = {
        'title': generate_unique_name('General Manager'),
        'description': 'Managing the people',
        'specification': None,
        'note': ''
    }
    response = ApiUtils.post(request, job_title_api, payload=payload)
    assert response.status == 200, f'Failed: {response.status} {response.text()}'
    request.dispose()

def test_update_organization_info(playwright, orangehrm_session_cookie):
    request = api_context(playwright, orangehrm_session_cookie)
    payload = {
        'name': 'OrangeHRM','registrationNumber': '1234','taxId': '5689','phone': '0123456789','fax': '9101',
        'email': 'info@orangehrm.com','note': 'HRM Software','street1': '538 Teal Plaza','street2': 'Mysore',
        'city': 'Secaucus','province': 'NJ','zipCode': '51217','country': 'US'
    }
    response = ApiUtils.put(request, organization_api, payload=payload)
    assert response.status == 200, f'Failed: {response.status} {response.text()}'
    request.dispose()
