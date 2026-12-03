def extract_url_features(url):

    features = {

        "length": len(url),

        "contains_hyphen": "-" in url,

        "contains_login":
            "login" in url.lower(),

        "contains_verify":
            "verify" in url.lower(),

        "contains_secure":
            "secure" in url.lower(),

        "contains_account":
            "account" in url.lower(),

        "contains_update":
            "update" in url.lower()
    }

    return features
