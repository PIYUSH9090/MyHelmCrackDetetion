Pointing a Domain to a New IP in DigitalOcean DNS

If you're using DigitalOcean DNS to manage your domain and need to update it to point to a new IP, follow these steps:

1. Create a DNS Zone in DigitalOcean

Go to the DigitalOcean Control Panel: https://cloud.digitalocean.com/

Navigate to "Networking" > "Domains".

Click "Add Domain", enter your domain name (e.g., concretecrackgallery.online), and click "Add Domain".

![DNS-DO](/docScreenshots/DNS-DigitalOcean.png)


2. Update Domain Nameservers in Your Registrar

Once the DNS zone is created, DigitalOcean provides nameservers, similar to the image below:

![DNS-DO](/docScreenshots/DNS-Nameservers-DigitalOcean.png)

Go to your domain registrar (e.g., GoDaddy, Namecheap, Hostinger).

Find the Nameservers section.

Replace existing nameservers with DigitalOcean’s nameservers:

ns1.digitalocean.com

ns2.digitalocean.com

ns3.digitalocean.com

![host](/docScreenshots/Hostinger-Nameservers-DigitalOcean.png)

Save changes and wait for the nameservers to propagate.

You can check if the nameservers are updated using https://www.whatsmydns.net/.

![dns-check](/docScreenshots/DNS-check.png)

3. Add an A Record to Point to Your Server IP

Click on your domain in DigitalOcean’s DNS settings.

Look for an A record (Type: A).

If it exists, click Edit; otherwise, click Add Record.

Configure it as follows:

Host: @ (or your subdomain like www)

Type: A

Value: <Your New IP>

TTL: Default or set to 300 for faster propagation.

Click Save Record.

![Binding IP](/docScreenshots/BindingIP-DigitalOcean.png)

4. (Optional) Add Subdomains

If you have subdomains (e.g., www.example.com), repeat the above steps for them.

If using a CNAME record (e.g., www.example.com → example.com), no changes are needed unless you’re altering the root domain.

5. Verify DNS Changes

After updating, verify the changes:

Run this command in the terminal:

nslookup example.com

or

dig example.com

Check propagation using https://www.whatsmydns.net/.

6. (Optional) Reduce DNS TTL for Faster Updates

If you anticipate frequent IP changes, reduce the Time-To-Live (TTL) to a lower value (e.g., 300 seconds).

This speeds up propagation for future changes.

7. Allow Time for Propagation

DNS updates can take anywhere from a few minutes to up to 48 hours globally, depending on TTL settings.

Your domain should now resolve to the new IP address successfully! 🚀

