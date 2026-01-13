import jwt

print(
    jwt.encode(
        {
        'sub': 'rafael',
        }, '123'
    )
)


print(
    jwt.decode(
        'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJyYWZhZWwifQ.2Q1ag-grgMGo7BSmtBV4dCw-xWBb4Scf-l066I-STjI',
        
        '123', 'HS256'
        )
)