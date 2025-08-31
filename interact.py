from web3 import Web3
import json

# Connect to local blockchain (e.g. Ganache)
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

with open("build/IdentityManager.json") as f:
    artifact = json.load(f)
abi = artifact["abi"]
bytecode = artifact["bytecode"]

acct = w3.eth.accounts[0]
IdentityManager = w3.eth.contract(abi=abi, bytecode=bytecode)

def deploy():
    tx_hash = IdentityManager.constructor().transact({"from": acct})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print("Deployed at:", tx_receipt.contractAddress)
    return tx_receipt.contractAddress

def load(address):
    return w3.eth.contract(address=address, abi=abi)

if __name__ == "__main__":
    addr = deploy()
    contract = load(addr)
    tx = contract.functions.createIdentity("Alice", "alice@example.com").transact({"from": acct})
    w3.eth.wait_for_transaction_receipt(tx)
    print(contract.functions.getIdentity(acct).call())
