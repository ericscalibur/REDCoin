import hashlib
import json
import os
import time
import random
from datetime import datetime
from os import path

usersmaster = {}     # { alias : User }
redchain = {}       #  { nonce : Block }

# ENHANCED: Bitcoin-like parameters for better education
txpb = 5                    # transactions per block (Bitcoin ~2000-3000)
DIFFICULTY_TARGET = 2       # number of leading zeros required (Bitcoin adjusts dynamically)
BLOCK_REWARD = 50.0        # reward for mining a block (Bitcoin started at 50, halves every 210k blocks)
HALVING_INTERVAL = 10      # halve reward every N blocks (Bitcoin: 210,000)
MIN_TX_FEE = 0.01          # minimum transaction fee (Bitcoin varies by network congestion)

commandsList = [
    "CreateNewUser", "ViewBalance", "ViewPublicKey", "ViewPrivateKey",
    "NumberOfUsers", "ViewAllAccounts", "NewTransaction", "ReviewTransaction",
    "ReviewUserTransactionHistory", "ValidateChain", "ViewBlock", "MineBlock",
    "ViewDifficulty", "HackDemo", "Quit"
]
play = True

def cls():
    os.system('cls' if os.name=='nt' else 'clear')

class REDBlock:
    def __init__(self, previousHash):
        self.transactions = {}
        self.hashCode = ""
        self.previousHash = previousHash
        self.nonce = '0'
        self.count = len(self.transactions)
        self.blockInception = datetime.now().strftime("%m/%d/%Y, %H:%M:%S")
        self.blockSigned = ""
        # ENHANCED: Add Merkle root concept (simplified)
        self.merkleRoot = ""
        # ENHANCED: Add block height for difficulty adjustment
        self.blockHeight = 0

class Transaction:
    def __init__(self, sender, sender_public_key, receiver, receiver_public_key, amount, fee=MIN_TX_FEE):
        self.sender = sender
        self.sender_pk = sender_public_key
        self.receiver = receiver
        self.receiver_pk = receiver_public_key
        self.amount = amount
        self.fee = fee  # ENHANCED: Transaction fees like Bitcoin
        self.timestamp = datetime.now().strftime("%m/%d/%Y, %H:%M:%S")
        self.ID = ""

class User:
    def __init__(self, alias):
        self.alias = alias
        self.timestamp = datetime.now().strftime("%m/%d/%Y, %H:%M:%S")
        # ENHANCED: More Bitcoin-like key generation (still simplified for education)
        random_seed = str(random.randint(1000000, 9999999))
        public_data = alias + self.timestamp + random_seed
        self.publickey = hashlib.sha256(public_data.encode()).hexdigest()
        private_data = self.timestamp + alias + self.publickey + random_seed
        self.privatekey = hashlib.sha256(private_data.encode()).hexdigest()
        self.REDCoin = 0.0

# ENHANCED: Calculate current mining difficulty based on block height
def get_current_difficulty():
    """
    EDUCATIONAL: Bitcoin adjusts difficulty every 2016 blocks to maintain 10-minute block times.
    This is a simplified version that increases difficulty every few blocks.
    """
    try:
        with open("REDChain.json", "r") as f:
            redchain = json.load(f)
        block_count = len(redchain)
        # Increase difficulty every 5 blocks for demonstration
        if block_count > 15:
            return DIFFICULTY_TARGET + 2
        elif block_count > 10:
            return DIFFICULTY_TARGET + 1
        elif block_count > 5:
            return DIFFICULTY_TARGET + 1
        return DIFFICULTY_TARGET
    except:
        return DIFFICULTY_TARGET

# ENHANCED: Calculate block reward (halves over time like Bitcoin)
def get_block_reward():
    """
    EDUCATIONAL: Bitcoin halves the mining reward every 210,000 blocks.
    This simplified version halves every 10 blocks for demonstration.
    """
    try:
        with open("REDChain.json", "r") as f:
            redchain = json.load(f)
        block_count = len(redchain)
        halvings = block_count // HALVING_INTERVAL
        return BLOCK_REWARD / (2 ** halvings)
    except:
        return BLOCK_REWARD

# ENHANCED: Merkle root calculation (simplified)
def calculate_merkle_root(transactions):
    """
    EDUCATIONAL: Bitcoin uses Merkle trees to efficiently summarize all transactions in a block.
    This is a simplified version that just hashes all transaction IDs together.
    Real Bitcoin uses a binary tree structure.
    """
    if not transactions:
        return "0" * 64

    tx_ids = list(transactions.keys())
    tx_ids.sort()  # Deterministic ordering
    combined = "".join(tx_ids)
    return hashlib.sha256(combined.encode()).hexdigest()

# ENHANCED: Comprehensive blockchain validation
def ValidateChain():
    """
    EDUCATIONAL: This shows how Bitcoin validates the entire blockchain.
    Every node can verify the complete history is valid and unchanged.
    """
    print("🔍 VALIDATING ENTIRE BLOCKCHAIN...")
    print("=" * 50)

    try:
        with open("REDChain.json", "r") as f:
            redchain = json.load(f)
    except:
        print("❌ No blockchain file found!")
        return False

    blocks = list(redchain.keys())
    if not blocks:
        print("❌ No blocks found!")
        return False

    valid = True
    total_supply = 0

    for i, block_id in enumerate(blocks):
        block = redchain[block_id]
        print(f"\n📦 Validating Block {i+1}/{len(blocks)}: {block_id[:16]}...")

        # Check if block hash is valid (starts with enough zeros)
        if block['hashCode'] != "not signed":
            difficulty = 2  # Simplified for demo
            required_zeros = "0" * difficulty
            if not block['hashCode'].startswith(required_zeros):
                print(f"❌ Invalid hash - doesn't meet difficulty requirement!")
                print(f"   Hash: {block['hashCode'][:20]}...")
                print(f"   Required: {required_zeros}...")
                valid = False
            else:
                print(f"✅ Valid hash: {block['hashCode'][:20]}...")

        # Check if previous hash links correctly
        if i > 0:
            prev_block = redchain[blocks[i-1]]
            if block['previousHash'] != prev_block['hashCode']:
                print(f"❌ Broken chain - previous hash mismatch!")
                print(f"   Expected: {prev_block['hashCode'][:20]}...")
                print(f"   Got: {block['previousHash'][:20]}...")
                valid = False
            else:
                print(f"✅ Valid chain link")

        # Count transactions
        tx_count = len(block['transactions'])
        print(f"📊 Transactions: {tx_count}")

        # Calculate total supply (mining rewards + transaction fees)
        if block['hashCode'] != "not signed":  # Only count mined blocks
            reward = get_block_reward()
            total_supply += reward
            print(f"💰 Block reward: {reward:.8f} REDCoin")

    print(f"\n{'✅ BLOCKCHAIN VALID!' if valid else '❌ BLOCKCHAIN INVALID!'}")
    print(f"📊 Total Supply from Mining: {total_supply:.8f} REDCoin")
    print(f"📊 Total Blocks: {len(blocks)}")
    print(f"\n📚 EDUCATIONAL NOTE:")
    print(f"In Bitcoin, every node validates the entire blockchain.")
    print(f"This ensures no one can cheat without consensus from the network.")
    return valid

# ENHANCED: Demonstrate blockchain "hacking" for education
def HackDemo():
    """
    EDUCATIONAL: This demonstrates why blockchain is secure by showing what happens
    when someone tries to modify historical transactions. Students can see how
    changing old data breaks the chain integrity.
    """
    print("🔓 BLOCKCHAIN HACKING DEMONSTRATION")
    print("=" * 50)
    print("This demo shows why blockchains are secure!")
    print("\n1. First, let's validate the current blockchain")
    print("2. Then we'll simulate a 'hack' attempt")
    print("3. Finally, see how it breaks the chain integrity")

    input("\nPress Enter to start validation...")

    # First validate the current chain
    print("\n🔍 STEP 1: Current blockchain validation")
    is_valid = ValidateChain()

    if not is_valid:
        print("\n⚠️  Chain is already invalid - please fix it first!")
        return

    print("\n💡 STEP 2: SIMULATING A HACK ATTEMPT")
    print("=" * 50)
    print("Let's pretend a hacker tries to:")
    print("- Give themselves 1,000,000 REDCoin")
    print("- Change a historical transaction")
    print("- Hide evidence of their crime")

    try:
        with open("UsersMaster.json", "r") as f:
            users = json.load(f)

        if users:
            user = list(users.keys())[0]
            original_balance = users[user]['REDCoin']
            print(f"\n🎯 Target: {user}")
            print(f"💰 Current balance: {original_balance:.8f} REDCoin")
            print(f"💰 Hacker's goal: 1,000,000.0 REDCoin")

            print(f"\n⚠️  WARNING: In this educational demo, hacking is 'easy' because:")
            print(f"   ✗ Data is stored in plain JSON files")
            print(f"   ✗ No network consensus required")
            print(f"   ✗ No cryptographic signatures")
            print(f"   ✗ No distributed validation")

            print(f"\n📚 In real Bitcoin, this hack would be IMPOSSIBLE because:")
            print(f"   ✓ Cryptographic signatures protect every transaction")
            print(f"   ✓ Thousands of nodes validate every block")
            print(f"   ✓ Changing history requires redoing ALL proof-of-work")
            print(f"   ✓ You'd need 51% of network's computing power")
            print(f"   ✓ Cost would exceed any possible benefit")

            hack_choice = input(f"\nDo you want to see the hack in action? (y/n): ")

            if hack_choice.lower() == 'y':
                # Simulate the hack
                print(f"\n🔓 PERFORMING 'HACK'...")
                users[user]['REDCoin'] = 1000000.0

                with open("UsersMaster.json", "w") as f:
                    json.dump(users, f, indent=4)

                print(f"✅ 'Hack' complete! {user} now has {users[user]['REDCoin']:,.0f} REDCoin")
                print(f"\n🔍 STEP 3: Let's see what happens to blockchain integrity...")

                input("Press Enter to validate chain after 'hack'...")

                print(f"\n📊 Validation result:")
                is_still_valid = ValidateChain()

                print(f"\n🤔 INTERESTING! The blockchain is still valid!")
                print(f"📚 This is because we only changed the balance file,")
                print(f"    but the transaction history in the blockchain is intact.")
                print(f"\n💡 In Bitcoin, balances are calculated from transaction history,")
                print(f"    so changing a 'balance file' wouldn't work at all!")

                # Restore original balance
                users[user]['REDCoin'] = original_balance
                with open("UsersMaster.json", "w") as f:
                    json.dump(users, f, indent=4)
                print(f"\n🔄 Balance restored to original value for demo purposes.")

    except Exception as e:
        print(f"❌ Error during hack demo: {e}")

def CreateNewUser():
    alias = input("Enter your Alias: ")

    try:
        with open("UsersMaster.json", "r+") as f:
            usersmaster = json.load(f)

            if alias in usersmaster.keys():
                print("❌ Alias already taken!")
                return
            else:
                user = User(alias)
                usersmaster[alias] = {
                    'publickey': user.publickey,
                    'privatekey': user.privatekey,
                    'REDCoin': user.REDCoin
                }
                f.seek(0)
                json.dump(usersmaster, f, indent=4)
                f.truncate()

                print("\n✅ New User Created!")
                print(f"👤 Alias: {user.alias}")
                print(f"🔑 Public Key: {user.publickey}")
                print(f"🔐 Private Key: {user.privatekey}")
                print(f"💰 REDCoin: {user.REDCoin}")
                print(f"\n📚 EDUCATIONAL NOTE:")
                print(f"In Bitcoin, your private key is everything! Never share it!")
                print(f"Anyone with your private key can spend your Bitcoin.")
    except FileNotFoundError:
        print("❌ UsersMaster.json not found. Please ensure the file exists.")
    except Exception as e:
        print(f"❌ Error creating user: {e}")

def ViewBalance():
    alias = input("What is your Alias: ")

    try:
        with open("UsersMaster.json") as f:
            usersmaster = json.load(f)

        if alias in usersmaster.keys():
            balance = usersmaster[alias]['REDCoin']
            print(f"💰 REDCoin Balance: {balance:.8f}")

            print(f"\n📚 EDUCATIONAL NOTE:")
            print(f"Bitcoin doesn't actually store 'balances' like this.")
            print(f"Instead, it uses UTXOs (Unspent Transaction Outputs).")
            print(f"Your wallet scans the blockchain to calculate your spendable balance.")
        else:
            print("❌ Alias not found")
    except Exception as e:
        print(f"❌ Error: {e}")

def ViewPublicKey():
    alias = input("What is your Alias: ")

    try:
        with open("UsersMaster.json") as f:
            usersmaster = json.load(f)

        if alias in usersmaster.keys():
            pk = usersmaster[alias]['publickey']
            print(f"🔑 Public Key: {pk}")
            print(f"\n📚 EDUCATIONAL NOTE:")
            print(f"Your public key is like your Bitcoin address - safe to share!")
            print(f"Bitcoin uses elliptic curve cryptography (secp256k1).")
            print(f"This demo uses SHA-256 for simplicity.")
        else:
            print("❌ Alias not found")
    except Exception as e:
        print(f"❌ Error: {e}")

def ViewPrivateKey():
    alias = input("What is your Alias: ")

    try:
        with open("UsersMaster.json") as f:
            usersmaster = json.load(f)

        if alias in usersmaster.keys():
            vk = usersmaster[alias]['privatekey']
            print(f"🔐 Private Key: {vk}")
            print(f"\n⚠️  WARNING: Never share your private key!")
            print(f"📚 EDUCATIONAL NOTE:")
            print(f"In Bitcoin, private keys are 256-bit numbers.")
            print(f"There are 2^256 possible keys - more than atoms in the universe!")
        else:
            print("❌ Alias not found")
    except Exception as e:
        print(f"❌ Error: {e}")

def NumberOfUsers():
    try:
        with open("UsersMaster.json", "r") as f:
            usersmaster = json.load(f)

        print(f"👥 Number of Users: {len(usersmaster)}")
        print(f"📚 Bitcoin has millions of addresses, but many belong to the same person.")
    except Exception as e:
        print(f"❌ Error: {e}")

def ViewAllAccounts():
    try:
        with open("UsersMaster.json", "r") as f:
            usersmaster = json.load(f)

        print("👥 ALL ACCOUNTS:")
        print("=" * 50)
        print(f"{'Alias':<15} {'Balance':<20}")
        print("-" * 35)

        total_supply = 0
        for alias, data in usersmaster.items():
            balance = data['REDCoin']
            total_supply += balance
            print(f"{alias:<15} {balance:<20.8f}")

        print("-" * 35)
        print(f"{'TOTAL SUPPLY':<15} {total_supply:<20.8f}")

        print(f"\n📚 EDUCATIONAL NOTE:")
        print(f"Bitcoin's total supply is capped at 21 million coins.")
        print(f"New coins are only created through mining rewards.")

    except Exception as e:
        print(f"❌ Error: {e}")

def ViewDifficulty():
    """Show current mining difficulty and statistics"""
    current_diff = get_current_difficulty()
    current_reward = get_block_reward()

    print(f"\n⚙️  MINING STATISTICS:")
    print("=" * 50)
    print(f"🎯 Current Difficulty: {current_diff}")
    print(f"💰 Block Reward: {current_reward:.8f} REDCoin")
    print(f"💸 Minimum TX Fee: {MIN_TX_FEE} REDCoin")
    print(f"📦 Transactions per Block: {txpb}")
    print(f"🔄 Halving Interval: {HALVING_INTERVAL} blocks")

    print(f"\n📚 EDUCATIONAL NOTE:")
    print(f"Bitcoin's difficulty adjusts every 2016 blocks (~2 weeks).")
    print(f"The goal is to maintain a 10-minute average block time.")
    print(f"As more miners join, difficulty increases automatically.")

# ENHANCED: Mining function that demonstrates proof-of-work
def MineBlock():
    """
    EDUCATIONAL: This demonstrates Bitcoin's proof-of-work mining process.
    Miners compete to find a nonce that makes the block hash meet the difficulty target.
    """
    print("⛏️  MINING DEMONSTRATION")
    print("=" * 50)

    try:
        with open("REDChain.json", "r+") as f:
            redchain = json.load(f)

            if not redchain:
                print("❌ No blocks to mine!")
                return

            # Get the latest block
            latest_block_id = list(redchain.keys())[-1]
            latest_block = redchain[latest_block_id]

            if latest_block['hashCode'] != "not signed":
                print("✅ Latest block already mined!")
                return

            # Start mining process
            print(f"🎯 Mining block with {latest_block['count']} transactions...")

            difficulty = get_current_difficulty()
            target = "0" * difficulty
            print(f"🎲 Difficulty: {difficulty} (hash must start with '{target}')")

            # Prepare data for hashing
            block_data = (latest_block['blockInception'] + latest_block['previousHash'])

            # Add all transaction IDs (simplified Merkle root)
            for tx_id in latest_block['transactions']:
                block_data += tx_id

            # Mining loop
            nonce = 0
            start_time = time.time()
            attempts = 0

            print(f"⛏️  Mining in progress...")

            while True:
                attempts += 1
                hash_input = block_data + str(nonce)
                block_hash = hashlib.sha256(hash_input.encode()).hexdigest()

                if attempts % 10000 == 0:  # Show progress
                    elapsed = time.time() - start_time
                    print(f"   Tried {attempts:,} nonces in {elapsed:.1f}s... Current: {block_hash[:16]}...")

                if block_hash.startswith(target):
                    # Found valid hash!
                    mining_time = time.time() - start_time

                    print(f"\n🎉 BLOCK MINED!")
                    print(f"⏱️  Time: {mining_time:.2f} seconds")
                    print(f"🎲 Attempts: {attempts:,}")
                    print(f"🔢 Winning Nonce: {nonce}")
                    print(f"🔐 Block Hash: {block_hash}")

                    # Update block
                    latest_block['hashCode'] = block_hash
                    latest_block['nonce'] = str(nonce)
                    latest_block['blockSigned'] = datetime.now().strftime("%m/%d/%Y, %H:%M:%S")
                    latest_block['merkleRoot'] = calculate_merkle_root(latest_block['transactions'])

                    # Award mining reward
                    miner = input("\nWho should receive the mining reward? (alias): ")
                    reward = get_block_reward()

                    try:
                        with open("UsersMaster.json", "r+") as user_file:
                            users = json.load(user_file)
                            if miner in users:
                                users[miner]['REDCoin'] += reward
                                print(f"💰 Mining reward: {reward:.8f} REDCoin awarded to {miner}")

                                user_file.seek(0)
                                json.dump(users, user_file, indent=4)
                                user_file.truncate()
                            else:
                                print(f"⚠️  Miner '{miner}' not found - reward lost!")
                    except Exception as e:
                        print(f"❌ Error awarding reward: {e}")

                    # Save updated blockchain
                    f.seek(0)
                    json.dump(redchain, f, indent=4)
                    f.truncate()

                    print(f"\n📚 EDUCATIONAL NOTE:")
                    print(f"In Bitcoin, miners compete globally to find the winning nonce.")
                    print(f"The winner gets the block reward + transaction fees.")
                    print(f"Current Bitcoin difficulty requires ~10^20 attempts!")
                    print(f"That's why Bitcoin mining uses specialized hardware (ASICs).")

                    break

                nonce += 1

                # Safety break to prevent infinite loop
                if attempts > 1000000:
                    print(f"\n⚠️  Mining stopped after 1M attempts for demo purposes.")
                    print(f"In Bitcoin, miners would continue until someone finds a solution.")
                    break

    except FileNotFoundError:
        print("❌ REDChain.json not found")
    except Exception as e:
        print(f"❌ Mining error: {e}")

def NewTransaction():
    try:
        f = open("UsersMaster.json", "r+")
        usersmaster = json.load(f)

        g = open("REDChain.json", "r+")
        redchain = json.load(g)

        recentBlockID = list(redchain)[-1]
        recentBlock = redchain[recentBlockID]
        recentCount = recentBlock['count']

        sender = input("Enter your Alias: ")
        if sender in usersmaster.keys():
            senderPrivateKey = input("Enter your Private Key: ")
            if senderPrivateKey == usersmaster[sender]['privatekey']:
                receiver = input("Enter Alias of Recipient: ")
                if receiver in usersmaster.keys():
                    amt = float(input("Enter the Amount: "))

                    # ENHANCED: Add transaction fee
                    fee_input = input(f"Enter transaction fee (minimum {MIN_TX_FEE}, press Enter for minimum): ")
                    fee = float(fee_input) if fee_input else MIN_TX_FEE
                    if fee < MIN_TX_FEE:
                        fee = MIN_TX_FEE
                        print(f"⚠️  Fee too low, using minimum: {MIN_TX_FEE}")

                    # Get User Data
                    senderBalance = usersmaster[sender]['REDCoin']
                    receiverBalance = usersmaster[receiver]['REDCoin']
                    senderPublicKey = usersmaster[sender]['publickey']
                    receiverPublicKey = usersmaster[receiver]['publickey']

                    total_cost = amt + fee

                    # Check that the amount + fee is available
                    if amt > 0 and total_cost <= senderBalance:
                        print("🔄 Processing transaction...")

                        newTX = Transaction(sender, senderPublicKey, receiver, receiverPublicKey, amt, fee)
                        newTX.timestamp = datetime.now().strftime("%m/%d/%Y, %H:%M:%S")

                        # ENHANCED: Better transaction ID generation
                        hashable = (str(newTX.timestamp) + sender + senderPublicKey +
                                   senderPrivateKey + receiver + receiverPublicKey +
                                   str(amt) + str(fee))
                        newTX.ID = hashlib.sha256(hashable.encode()).hexdigest()

                        if recentCount < txpb:
                            print("📝 Adding transaction to current block...")
                            # Add Transaction To Current Block
                            redchain[recentBlockID]['transactions'][newTX.ID] = {
                                "sender": newTX.sender,
                                "sender_public_key": newTX.sender_pk,
                                "receiver": newTX.receiver,
                                "receiver_public_key": newTX.receiver_pk,
                                "amount": newTX.amount,
                                "fee": newTX.fee,
                                "timestamp": newTX.timestamp
                            }
                            # Update Block Count
                            redchain[recentBlockID]['count'] = len(redchain[recentBlockID]['transactions'])
                            print(f"📊 Block Count: {redchain[recentBlockID]['count']}/{txpb}")

                        elif recentCount == txpb:
                            print("📦 Block is full - creating new block...")

                            # Mine current block (simplified for demo)
                            print("⛏️  Auto-mining current block...")
                            nonce = int(recentBlock['nonce'])
                            prevHash = recentBlock['previousHash']
                            blockIncept = recentBlock['blockInception']
                            hashthis = blockIncept + prevHash

                            for tx in recentBlock['transactions']:
                                hashthis += tx

                            # Find valid nonce
                            difficulty = get_current_difficulty()
                            target = "0" * difficulty

                            while True:
                                hash_this = hashthis + str(nonce)
                                signHash = hashlib.sha256(hash_this.encode()).hexdigest()

                                if signHash.startswith(target):
                                    break
                                nonce += 1

                            # Sign recent block
                            recentBlock['hashCode'] = signHash
                            recentBlock['nonce'] = str(nonce)
                            recentBlock['blockSigned'] = datetime.now().strftime("%m/%d/%Y, %H:%M:%S")
                            recentBlock['merkleRoot'] = calculate_merkle_root(recentBlock['transactions'])

                            print(f"✅ Block Signed!")
                            print(f"🔐 HashCode: {signHash}")
                            print(f"🎲 Nonce: {nonce}")

                            # Create a new block
                            newBlock = REDBlock(signHash)
                            shashasha = newBlock.blockInception + newBlock.previousHash
                            newBlockID = hashlib.sha256(shashasha.encode()).hexdigest()

                            # Add new transaction to new block
                            redchain[newBlockID] = {
                                "transactions": {
                                    newTX.ID: {
                                        "sender": newTX.sender,
                                        "sender_public_key": newTX.sender_pk,
                                        "receiver": newTX.receiver,
                                        "receiver_public_key": newTX.receiver_pk,
                                        "amount": newTX.amount,
                                        "fee": newTX.fee,
                                        "timestamp": newTX.timestamp
                                    }
                                },
                                "blockInception": newBlock.blockInception,
                                "blockSigned": "not signed yet",
                                "hashCode": "not signed",
                                "previousHash": newBlock.previousHash,
                                "nonce": "0",
                                "count": 1,
                                "merkleRoot": "",
                                "blockHeight": len(redchain)
                            }

                        # Process Transaction (subtract fee from sender)
                        usersmaster[newTX.receiver]['REDCoin'] = receiverBalance + float(newTX.amount)
                        usersmaster[newTX.sender]['REDCoin'] = senderBalance - total_cost

                        # Write to files
                        f.seek(0)
                        json.dump(usersmaster, f, indent=4)
                        f.truncate()

                        g.seek(0)
                        json.dump(redchain, g, indent=4)
                        g.truncate()

                        time.sleep(1)
                        print("\n✅ Transaction Confirmed!")
                        print(f"🆔 TxID: {newTX.ID}")
                        print(f"💰 Amount: {newTX.amount} REDCoin")
                        print(f"💸 Fee: {newTX.fee} REDCoin")
                        print(f"📊 Total Cost: {total_cost} REDCoin")

                        print(f"\n📚 EDUCATIONAL NOTE:")
                        print(f"Bitcoin transactions aren't instant like this demo.")
                        print(f"They must wait for network confirmation (usually ~10 minutes).")

                    else:
                        print(f"❌ Insufficient REDCoin. Need: {total_cost:.8f}, Have: {senderBalance:.8f}")
                else:
                    print("❌ Receiver alias not found")
            else:
                print("❌ Incorrect Private Key")
        else:
            print("❌ Sender alias not found")

        f.close()
        g.close()

    except FileNotFoundError as e:
        print(f"❌ File not found: {e}")
    except ValueError as e:
        print(f"❌ Invalid input: {e}")
    except Exception as e:
        print(f"❌ Transaction error: {e}")

def ReviewTransaction():
    try:
        with open("REDChain.json", "r") as f:
            redchain = json.load(f)

        txID = input("What is the Transaction ID? ")
        counter = 0

        for blockID in redchain.keys():
            counter = counter + 1

            if txID in redchain[blockID]['transactions'].keys():
                tx = redchain[blockID]['transactions'][txID]

                if redchain[blockID]['hashCode'] != "not signed":
                    print("\n📋 TRANSACTION DETAILS:")
                    print("=" * 50)
                    print(f"🆔 Transaction ID: {txID}")
                    print(f"👤 Sender: {tx['sender']}")
                    print(f"👤 Receiver: {tx['receiver']}")
                    print(f"💰 Amount: {tx['amount']} REDCoin")
                    if 'fee' in tx:
                        print(f"💸 Fee: {tx['fee']} REDCoin")
                    print(f"⏰ Time: {tx['timestamp']}")
                    print(f
