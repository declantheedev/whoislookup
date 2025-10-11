import whois
import pprint 

def lookup_domain(domain):
    try:
        info = whois.whois(domain)
        return info
    except Exception as e:
        return {"error": str(e)}
    
