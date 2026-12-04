LINK: https://github.com/Mrivu/CSB_Project
Requierments are the same as the course material (django, etc)
In the project folder run "python3 manage.py runserver"

registered users | username:password:
admin:admin
ville:vallaton

overview:
The app is a website for users to create and bid on auctions. Users can close their own auctions when they want and then the user who bid the most and can afford their bid completes a transaction with the auction's owner. If there are no bids, the auction closes without a transaction. As more bids are made, the minimum bid size increases accordingly.

The database contains some auctions already. Do not delete/close them as they are relevant to displaying the flaws.
If you want to try the app yourself feel free to create new auctions for that purpose.

FLAW 1: BROKEN ACCESS CONTROL
https://github.com/Mrivu/CSB_Project/blob/main/auctionApp/views.py#L125
Users can close and delete their auction with a button only shown to the owner, that redirects
to view/"id"/close/. However, users who are not the owner can still make a post request there and close the auction.
You can test this without the need to login at /hacking. Copy the name of the auction you want to delete, like CloseWithHacking. Then, paste it into the input field and press the close button.
Fix: Let's check that the user who is closing the auction is the same user as the owner. (Uncomment 126-129)
When fixed, trying to delete it just reroutes you to the profile page (or login if you weren't already logged in).

FLAW 2: INJECTION
https://github.com/Mrivu/CSB_Project/blob/main/auctionApp/views.py#L80
The Django models are protected from SQL injection, so this flaw can easily be fixed by just using them instead.
For the purpose of demonstrating this flaw, my code currently gets the auctions based on their name using raw SQL.
The name of an auction for example, is AmazingAuction";--, which will redirect to AmazingAuction, allowing an user to spam redirects to a singular auction.
Fix: To fix, let's fully use the Django models and no raw sql. Additionally, instead of getting the auction by it's name, let's use an uuid. We need to uncomment many rows here, but the program works with both versions so you can leave the code as it is after.
(Uncomment views.py: 78, 97, 121. urls.py: 10, 12, 14. profile.html: 8, 23)
(Comment views.py: 76, 77, 98, 99, 122, 123. urls.py: 11, 13, 15. profile.html: 9, 24)

FLAW 3: IDENTIFICATION AND AUTHENTICATION FAILURES
https://github.com/Mrivu/CSB_Project/blob/main/auctionApp/views.py#L27
There is currently no brute force blocking and the attacker may guess an users password infinitely. The attacker could write a script that tries popular passwords from a long list tens of thousands of passwords long. To stop this we need to limit the amount of wrong passwords a user can enter before something happens.
Fix: After 3 failed tries, lock the user out of trying for the session, as the tries are stored in requests.session.
(Uncomment 28)

FLAW 4: SECURITY LOGGING AND MONITORING FAILURES
https://github.com/Mrivu/CSB_Project/blob/main/auctionApp/views.py#L13
Currently, nothing is logged. There is no way to see if anyone does malicious things or track things on the site. There is also no picture to be taken.
Fix: Let's implement logging with Django. There are a couple of custom debugs, for example logging in and when something malicious is happening, which is logged as a warning. Logs can be found at CSB_project/debug.log.
(Uncomment views.py: 14. settings.py: 134-151)

FLAW 5: SECURITY MISCONFIGURATION
The user admin has a weak default password: admin. It's easy to guess and an attacker could breach the site even without a brute force script.
Fix: Go to /admin and login as admin. There you can change the password. It must follow requierments there, making admin an invalid password.
There is nothing to uncommit for this flaw.

Cryptographic Failures
My app doesn't use any encryption algorithims, outside djangos secure ones. Additionally the app doesn't store any sensitive data or pass it as plaintext. If there was any sensitive data, like credit card numbers stored in the models, I would install a package that decrypts/encrypts data (like django-encryption for example). Then, store the hashed data in the models and decrypt it when it's needed in the code. This way the data isn't visible in the database. I'll also be careful with functions that return the decrypted value without any checks or purpose and hide the encryption key so that it isn't visible to attackers.

CSRF
I tried to implement it, but I failed. Ultimately where I got stuck was that the session cookie wasn't passed from the attacking site. I tried running two servers. On server 1, the owner of a target auction was logged in. On server 2, no one was logged in but the server sent a post request to delete the target auction. However, since no session cookie was passed it asked for a login. I was able to pass the csrf guard by adding a @csrf_exempt decorator to the function the attack uses.