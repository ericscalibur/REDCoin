import hashlib
import json
import os
import random
import time
from datetime import datetime
from os import path

usersmaster = {}  # { alias : User }
redchain = {}  #  { nonce : Block }

# User's Custom Cryptocurrency Parameters (set during initialization)
CURRENCY_NAME = ""
TICKER_SYMBOL = ""
GENESIS_MESSAGE = ""
FOUNDER_ALIAS = ""

# ENHANCED: Bitcoin-like parameters for better education
txpb = 5  # transactions per block (Bitcoin ~2000-3000)
DIFFICULTY_TARGET = 2  # number of leading zeros required (Bitcoin adjusts dynamically)
CURRENT_DIFFICULTY = 2  # manually adjustable difficulty
BLOCK_REWARD = (
    50.0  # reward for mining a block (Bitcoin started at 50, halves every 210k blocks)
)
HALVING_INTERVAL = 10  # halve reward every N blocks (Bitcoin: 210,000)
MIN_TX_FEE = 0.01  # minimum transaction fee (Bitcoin varies by network congestion)

commandsList = [
    "CreateNewUser",
    "ViewBalance",
    "ViewPublicKey",
    "ViewPrivateKey",
    "NumberOfUsers",
    "ViewAllAccounts",
    "NewTransaction",
    "ReviewTransaction",
    "ReviewUserTransactionHistory",
    "ValidateChain",
    "ViewBlock",
    "MineBlock",
    "ViewDifficulty",
    "HackDemo",
    "Quit",
]
play = True


def cls():
    os.system("cls" if os.name == "nt" else "clear")


def initialize_cryptocurrency():
    """
    Narrative-driven cryptocurrency creation experience
    Takes the user through Satoshi's journey of creating Bitcoin
    """
    global CURRENCY_NAME, TICKER_SYMBOL, GENESIS_MESSAGE, FOUNDER_ALIAS

    cls()
    print("🚀 WELCOME TO COINCHAIN 🚀")
    print("=" * 60)
    print("📚 The Interactive Cryptocurrency Creation Experience")
    print("=" * 60)
    print()

    print("🎭 THE YEAR IS 2008...")
    print("The financial world is in crisis. Banks are failing.")
    print("You have a revolutionary idea: a decentralized digital currency")
    print("that doesn't rely on banks or governments.")
    print()
    print("You are about to become the creator of a new form of money...")
    print()

    input("Press Enter to begin your journey... 🌟")
    cls()

    # Chapter 1: Naming Your Currency
    print("📖 CHAPTER 1: THE VISION")
    print("=" * 30)
    print()
    print("Every great currency needs a memorable name.")
    print("Bitcoin, Ethereum, Litecoin - what will yours be called?")
    print()

    while True:
        CURRENCY_NAME = input("💡 Enter your cryptocurrency name: ").strip()
        if CURRENCY_NAME and len(CURRENCY_NAME) <= 20:
            break
        print("Please enter a valid name (1-20 characters)")

    while True:
        TICKER_SYMBOL = (
            input(f"🏷️  Enter ticker symbol for {CURRENCY_NAME} (3-4 letters): ")
            .strip()
            .upper()
        )
        if TICKER_SYMBOL and 2 <= len(TICKER_SYMBOL) <= 4:
            break
        print("Please enter 2-4 letters for the ticker")

    print(f"\n✨ Excellent! {CURRENCY_NAME} ({TICKER_SYMBOL}) will change the world!")
    input("\nPress Enter to continue... 🚀")
    cls()

    # Chapter 2: Genesis Message
    print("📖 CHAPTER 2: THE GENESIS MESSAGE")
    print("=" * 35)
    print()
    print("The genesis block needs a message - a timestamp proving when")
    print("your currency was born. Bitcoin used a newspaper headline:")
    print()
    print('"The Times 03/Jan/2009 Chancellor on brink of second bailout for banks"')
    print()
    print("What message will mark the birth of your currency?")
    print()

    GENESIS_MESSAGE = input("📰 Enter your genesis message: ").strip()
    if not GENESIS_MESSAGE:
        GENESIS_MESSAGE = f"The birth of {CURRENCY_NAME} - A new era of digital money"

    print(f'\n📰 Genesis message: "{GENESIS_MESSAGE}"')
    input("\nPress Enter to continue... 💫")
    cls()

    # Chapter 3: Your Identity
    print("📖 CHAPTER 3: THE FOUNDER")
    print("=" * 25)
    print()
    print("You need an identity. Satoshi Nakamoto chose a pseudonym")
    print("and remained anonymous. What will you be known as?")
    print()

    while True:
        FOUNDER_ALIAS = input("👤 Enter your founder alias: ").strip()
        if FOUNDER_ALIAS and len(FOUNDER_ALIAS) <= 25:
            break
        print("Please enter a valid alias (1-25 characters)")

    print(f"\n👋 Welcome, {FOUNDER_ALIAS} - founder of {CURRENCY_NAME}!")
    input("\nPress Enter to create your cryptocurrency... 🎉")
    cls()

    # Create initial files
    create_genesis_blockchain()
    create_founder_user()

    print("🎉 CONGRATULATIONS! 🎉")
    print("=" * 30)
    print(f"You have successfully created {CURRENCY_NAME}!")
    print()
    print("📊 Your Cryptocurrency:")
    print(f"   Name: {CURRENCY_NAME}")
    print(f"   Symbol: {TICKER_SYMBOL}")
    print(f"   Founder: {FOUNDER_ALIAS}")
    print(f'   Genesis: "{GENESIS_MESSAGE}"')
    print()
    print("Your genesis block awaits mining...")
    print("Your founder account has been created...")
    print()
    input("Press Enter to enter the main system... 🚀")
    cls()


def create_genesis_blockchain():
    """Create the genesis block for the user's currency"""
    genesis_block = {
        "transactions": {},
        "blockInception": "2009-01-03 18:15:05.000000",
        "blockSigned": "not signed",
        "hashCode": "not signed",
        "previousHash": "0000000000000000000000000000000000000000000000000000000000000000",
        "nonce": "0",
        "count": 0,
        "difficulty": DIFFICULTY_TARGET,
        "merkleRoot": "0000000000000000000000000000000000000000000000000000000000000000",
        "message": GENESIS_MESSAGE,
        "currency_name": CURRENCY_NAME,
        "ticker_symbol": TICKER_SYMBOL,
    }

    blockchain = {"GENESISBLOCK": genesis_block}

    with open("Chain.json", "w") as f:
        json.dump(blockchain, f, indent=2)


def create_founder_user():
    """Create the founder user account"""
    founder_user = User(FOUNDER_ALIAS)
    users = {
        FOUNDER_ALIAS: {
            "publickey": founder_user.publickey,
            "privatekey": founder_user.privatekey,
            "REDCoin": 0.0,
        }
    }

    with open("Users.json", "w") as f:
        json.dump(users, f, indent=2)


def check_initialization():
    """Check if the cryptocurrency has been initialized"""
    if not CURRENCY_NAME:
        print("🚨 Cryptocurrency not initialized!")
        print("Please run the program to create your currency first.")
        return False
    return True


class REDBlock:
    def __init__(self, previousHash):
        self.transactions = {}
        self.hashCode = ""
        self.previousHash = previousHash
        self.nonce = "0"
        self.count = len(self.transactions)
        self.blockInception = datetime.now().strftime("%m/%d/%Y, %H:%M:%S")
        self.blockSigned = ""
        # ENHANCED: Add Merkle root concept (simplified)
        self.merkleRoot = ""
        # ENHANCED: Add block height for difficulty adjustment
        self.blockHeight = 0


class Transaction:
    def __init__(
        self,
        sender,
        sender_public_key,
        receiver,
        receiver_public_key,
        amount,
        fee=MIN_TX_FEE,
    ):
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
        with open("Chain.json", "r") as f:
            redchain = json.load(f)
        block_count = len(redchain)
        # Increase difficulty every 5 blocks for demonstration
        if block_count > 15:
            return DIFFICULTY_TARGET + 2
        elif block_count > 10:
            return DIFFICULTY_TARGET + 1
        elif block_count > 5:
            return DIFFICULTY_TARGET + 1
        return CURRENT_DIFFICULTY
    except:
        return CURRENT_DIFFICULTY


# ENHANCED: Calculate block reward (halves over time like Bitcoin)
def get_block_reward():
    """
    EDUCATIONAL: Bitcoin halves the mining reward every 210,000 blocks.
    This simplified version halves every 10 blocks for demonstration.
    """
    try:
        with open("Chain.json", "r") as f:
            redchain = json.load(f)
        block_count = len(redchain)
        halvings = block_count // HALVING_INTERVAL
        return BLOCK_REWARD / (2**halvings)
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
        with open("Chain.json", "r") as f:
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
        print(f"\n📦 Validating Block {i + 1}/{len(blocks)}: {block_id[:16]}...")

        # Check if block hash is valid (starts with enough zeros)
        if block["hashCode"] != "not signed":
            # Use stored difficulty if available, otherwise calculate historical difficulty
            if "difficulty" in block:
                difficulty = block["difficulty"]
            else:
                # Fallback: calculate what difficulty would have been for this block position
                difficulty = DIFFICULTY_TARGET
                if i > 15:
                    difficulty = DIFFICULTY_TARGET + 2
                elif i > 10:
                    difficulty = DIFFICULTY_TARGET + 1
                elif i > 5:
                    difficulty = DIFFICULTY_TARGET + 1

            required_zeros = "0" * difficulty
            if not block["hashCode"].startswith(required_zeros):
                print(f"❌ Invalid hash - doesn't meet difficulty requirement!")
                print(
                    f"   Expected {difficulty} leading zeros, got: {block['hashCode'][:10]}..."
                )
                valid = False
            else:
                print(
                    f"✅ Valid hash with difficulty {difficulty}: {block['hashCode'][:20]}..."
                )

        # Check if previous hash links correctly
        if i > 0:
            prev_block = redchain[blocks[i - 1]]
            if block["previousHash"] != prev_block["hashCode"]:
                print(f"❌ Broken chain - previous hash mismatch!")
                valid = False
            else:
                print(f"✅ Valid chain link")

        # Count transactions
        tx_count = len(block["transactions"])
        print(f"📊 Transactions: {tx_count}")

        # Calculate total supply (mining rewards)
        if block["hashCode"] != "not signed":  # Only count mined blocks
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
    when someone tries to modify historical transactions.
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
    print(f"Let's pretend a hacker tries to give themselves 1,000,000 {CURRENCY_NAME}")

    try:
        with open("Users.json", "r") as f:
            users = json.load(f)

        if users:
            user = list(users.keys())[0]
            original_balance = users[user]["REDCoin"]
            print(f"\n🎯 Target: {user}")
            print(f"💰 Current balance: {original_balance:.8f} {CURRENCY_NAME}")
            print(f"💰 Hacker's goal: 1,000,000.0 {CURRENCY_NAME}")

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

            hack_choice = input(f"\nDo you want to see the hack in action? (y/n): ")

            if hack_choice.lower() == "y":
                # Simulate the hack
                print(f"\n🔓 PERFORMING 'HACK'...")
                users[user]["REDCoin"] = 1000000.0

                with open("Users.json", "w") as f:
                    json.dump(users, f, indent=4)

                print(
                    f"✅ 'Hack' complete! {user} now has {users[user]['REDCoin']:,.0f} {CURRENCY_NAME}"
                )

                # Restore original balance
                users[user]["REDCoin"] = original_balance
                with open("Users.json", "w") as f:
                    json.dump(users, f, indent=4)
                print(f"\n🔄 Balance restored for demo purposes.")

    except Exception as e:
        print(f"❌ Error during hack demo: {e}")


# ENHANCED: Mining function that demonstrates proof-of-work
def MineBlock():
    """
    EDUCATIONAL: This demonstrates Bitcoin's proof-of-work mining process.
    Miners compete to find a nonce that makes the block hash meet the difficulty target.
    """
    print("⛏️  MINING DEMONSTRATION")
    print("=" * 50)

    try:
        with open("Chain.json", "r+") as f:
            redchain = json.load(f)

            if not redchain:
                print("❌ No blocks to mine!")
                return

            # Get the latest block
            latest_block_id = list(redchain.keys())[-1]
            latest_block = redchain[latest_block_id]

            if latest_block["hashCode"] != "not signed":
                print("✅ Latest block already mined!")
                return

            # Ask who is mining (Bitcoin-accurate: miner is known before mining starts)
            miner = input("Who is mining this block? (alias): ")

            try:
                with open("Users.json", "r") as user_file:
                    users = json.load(user_file)
                    if miner not in users:
                        print(
                            f"❌ Miner '{miner}' not found! Please create user first."
                        )
                        return
            except:
                print("❌ Cannot read users file!")
                return

            # Create coinbase transaction for mining reward
            reward = get_block_reward()
            coinbase_tx_id = "coinbase_" + latest_block_id + "_" + str(int(time.time()))

            coinbase_transaction = {
                "sender": "coinbase",
                "sender_public_key": "0000000000000000000000000000000000000000000000000000000000000000",
                "receiver": miner,
                "receiver_public_key": users[miner]["publickey"],
                "amount": reward,
                "fee": 0.0,
                "timestamp": datetime.now().strftime("%m/%d/%Y, %H:%M:%S"),
            }

            # Add coinbase transaction to block
            latest_block["transactions"][coinbase_tx_id] = coinbase_transaction
            latest_block["count"] = len(latest_block["transactions"])

            print(
                f"💰 Added coinbase transaction: {reward:.8f} REDCoin reward to {miner}"
            )

            # Start mining process
            print(f"🎯 Mining block with {latest_block['count']} transactions...")

            difficulty = get_current_difficulty()
            target = "0" * difficulty
            print(f"🎲 Difficulty: {difficulty} (hash must start with '{target}')")

            # Prepare data for hashing
            block_data = latest_block["blockInception"] + latest_block["previousHash"]

            # Add all transaction IDs (simplified Merkle root)
            for tx_id in latest_block["transactions"]:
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
                    print(
                        f"   Tried {attempts:,} nonces in {elapsed:.1f}s... Current: {block_hash[:16]}..."
                    )

                if block_hash.startswith(target):
                    # Found valid hash!
                    mining_time = time.time() - start_time

                    print(f"\n🎉 BLOCK MINED!")
                    print(f"⏱️  Time: {mining_time:.6f} seconds")
                    print(f"🔢 Winning Nonce: {nonce}")
                    print(f"🔐 Block Hash: {block_hash}")

                    # Update block
                    latest_block["hashCode"] = block_hash
                    latest_block["nonce"] = str(nonce)
                    latest_block["difficulty"] = difficulty
                    latest_block["blockSigned"] = datetime.now().strftime(
                        "%m/%d/%Y, %H:%M:%S"
                    )
                    latest_block["merkleRoot"] = calculate_merkle_root(
                        latest_block["transactions"]
                    )

                    # Mining reward is now handled via coinbase transaction (processed below)
                    print(
                        f"💰 Coinbase transaction will award {reward:.8f} REDCoin to {miner}"
                    )

                    # Process all transactions in the newly mined block
                    print(
                        f"\n🔄 Processing {len(latest_block['transactions'])} transactions..."
                    )

                    try:
                        with open("Users.json", "r+") as user_file:
                            users = json.load(user_file)

                            for tx_id, tx in latest_block["transactions"].items():
                                sender = tx["sender"]
                                receiver = tx["receiver"]
                                amount = float(tx["amount"])
                                fee = float(tx["fee"])

                                if sender == "coinbase":
                                    # Process coinbase transaction (mining reward)
                                    if receiver in users:
                                        users[receiver]["REDCoin"] += amount
                                        print(
                                            f"  💰 Mining reward: {amount} REDCoin → {receiver}"
                                        )
                                    else:
                                        print(f"  ❌ Miner '{receiver}' not found!")
                                else:
                                    # Process regular transaction
                                    total_cost = amount + fee
                                    if sender in users and receiver in users:
                                        users[sender]["REDCoin"] -= total_cost
                                        users[receiver]["REDCoin"] += amount
                                        print(
                                            f"  ✅ Confirmed: {sender} → {receiver} ({amount} REDCoin)"
                                        )
                                    else:
                                        print(
                                            f"  ❌ Error: User not found for transaction {tx_id}"
                                        )

                            # Save updated user balances
                            user_file.seek(0)
                            json.dump(users, user_file, indent=4)
                            user_file.truncate()

                    except Exception as e:
                        print(f"❌ Error processing transactions: {e}")

                    # Save updated blockchain
                    f.seek(0)
                    json.dump(redchain, f, indent=4)
                    f.truncate()

                    print(f"\n📚 EDUCATIONAL NOTE:")
                    print(
                        f"Mining rewards are paid via 'coinbase transactions' - the first"
                    )
                    print(
                        f"transaction in every block. These create new coins from nothing!"
                    )
                    print(
                        f"In Bitcoin, miners compete globally to find the winning nonce."
                    )
                    print(f"The winner gets the block reward + transaction fees.")
                    print(f"Current Bitcoin difficulty requires ~10^20 attempts!")

                    break

                nonce += 1

                # Safety break to prevent infinite loop
                if attempts > 100000:
                    print(f"\n⚠️  Mining stopped after 100k attempts for demo purposes.")
                    print(
                        f"In Bitcoin, miners would continue until someone finds a solution."
                    )
                    break

    except FileNotFoundError:
        print("❌ Chain.json not found")
    except Exception as e:
        print(f"❌ Mining error: {e}")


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


def CreateNewUser():
    if not check_initialization():
        return

    while True:
        alias = input("Enter your Alias: ").strip()
        if alias and len(alias) <= 25:
            break
        print("Please enter a valid alias (1-25 characters)")

    try:
        with open("Users.json", "r+") as f:
            usersmaster = json.load(f)

            if alias in usersmaster.keys():
                print("❌ Alias already taken!")
                return
            else:
                user = User(alias)
                usersmaster[alias] = {
                    "publickey": user.publickey,
                    "privatekey": user.privatekey,
                    "REDCoin": user.REDCoin,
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
    except Exception as e:
        print(f"❌ Error creating user: {e}")


def ViewBalance():
    if not check_initialization():
        return

    alias = input("What is your Alias: ")

    try:
        with open("Users.json", "r") as f:
            usersmaster = json.load(f)

        if alias in usersmaster.keys():
            balance = usersmaster[alias]["REDCoin"]
            print(f"💰 {CURRENCY_NAME} Balance: {balance:.8f} {TICKER_SYMBOL}")

            print(f"\n📚 EDUCATIONAL NOTE:")
            print(f"Bitcoin doesn't actually store 'balances' like this.")
            print(f"Instead, it uses UTXOs (Unspent Transaction Outputs).")
            print(
                f"Your wallet scans the blockchain to calculate your spendable balance."
            )
        else:
            print("❌ Alias not found")
    except Exception as e:
        print(f"❌ Error: {e}")


def ViewPublicKey():
    if not check_initialization():
        return

    alias = input("What is your Alias: ")

    try:
        with open("Users.json", "r") as f:
            usersmaster = json.load(f)

        if alias in usersmaster.keys():
            pk = usersmaster[alias]["publickey"]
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
    if not check_initialization():
        return

    alias = input("What is your Alias: ")

    try:
        with open("Users.json", "r") as f:
            usersmaster = json.load(f)

        if alias in usersmaster.keys():
            vk = usersmaster[alias]["privatekey"]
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
    if not check_initialization():
        return

    try:
        with open("Users.json", "r") as f:
            usersmaster = json.load(f)

        print(f"👥 Number of Users: {len(usersmaster)}")
        print(
            f"📚 Bitcoin has millions of addresses, but many belong to the same person."
        )
    except Exception as e:
        print(f"❌ Error: {e}")


def ViewAllAccounts():
    if not check_initialization():
        return

    try:
        with open("Users.json", "r") as f:
            usersmaster = json.load(f)

        print(f"👥 ALL USER ACCOUNTS:")
        print("=" * 35)
        print(f"{'ALIAS':<15} {'BALANCE':<20}")
        print("-" * 35)

        total_supply = 0
        for alias, data in usersmaster.items():
            balance = data["REDCoin"]
            total_supply += balance
            print(f"{alias:<15} {balance:<20.8f} {TICKER_SYMBOL}")

        print("-" * 35)
        print(f"{'TOTAL SUPPLY':<15} {total_supply:<20.8f} {TICKER_SYMBOL}")

        print(f"📚 EDUCATIONAL NOTE:")
        print(f"{CURRENCY_NAME}'s total supply grows through mining rewards.")
        print(f"New coins are introduced into circulation through mining rewards.")

    except Exception as e:
        print(f"❌ Error: {e}")


def NewTransaction():
    if not check_initialization():
        return

    try:
        f = open("Users.json", "r+")
        usersmaster = json.load(f)

        g = open("Chain.json", "r+")
        redchain = json.load(g)

        recentBlockID = list(redchain)[-1]
        recentBlock = redchain[recentBlockID]

        # Check if most recent block is already signed
        if recentBlock["hashCode"] != "not signed":
            print("📦 Most recent block is already mined. Creating new block...")

            # Create new block
            newBlockID = hashlib.sha256(str(datetime.now()).encode()).hexdigest()
            newBlock = {
                "transactions": {},
                "blockInception": datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f"),
                "blockSigned": "not signed",
                "hashCode": "not signed",
                "previousHash": recentBlock["hashCode"],
                "nonce": "0",
                "count": 0,
                "difficulty": get_current_difficulty(),
                "merkleRoot": "",
            }

            redchain[newBlockID] = newBlock
            recentBlockID = newBlockID
            recentBlock = newBlock

        recentCount = recentBlock["count"]

        sender = input("Enter your Alias: ")
        if sender in usersmaster.keys():
            senderPrivateKey = input("Enter your Private Key: ")
            if senderPrivateKey == usersmaster[sender]["privatekey"]:
                receiver = input("Enter Alias of Recipient: ")
                if receiver in usersmaster.keys():
                    amt = float(input("Enter the Amount: "))

                    # ENHANCED: Add transaction fee
                    fee_input = input(
                        f"Enter transaction fee (minimum {MIN_TX_FEE}, press Enter for minimum): "
                    )
                    fee = float(fee_input) if fee_input else MIN_TX_FEE
                    if fee < MIN_TX_FEE:
                        fee = MIN_TX_FEE
                        print(f"⚠️  Fee too low, using minimum: {MIN_TX_FEE}")

                    # Get User Data
                    senderBalance = usersmaster[sender]["REDCoin"]
                    receiverBalance = usersmaster[receiver]["REDCoin"]
                    senderPublicKey = usersmaster[sender]["publickey"]
                    receiverPublicKey = usersmaster[receiver]["publickey"]

                    total_cost = amt + fee

                    # Check that the amount + fee is available
                    if amt > 0 and total_cost <= senderBalance:
                        print("🔄 Processing transaction...")

                        newTX = Transaction(
                            sender,
                            senderPublicKey,
                            receiver,
                            receiverPublicKey,
                            amt,
                            fee,
                        )
                        newTX.timestamp = datetime.now().strftime("%m/%d/%Y, %H:%M:%S")

                        # ENHANCED: Better transaction ID generation
                        hashable = (
                            str(newTX.timestamp)
                            + sender
                            + senderPublicKey
                            + senderPrivateKey
                            + receiver
                            + receiverPublicKey
                            + str(amt)
                            + str(fee)
                        )
                        newTX.ID = hashlib.sha256(hashable.encode()).hexdigest()

                        # Check if current block is getting full
                        if recentCount >= txpb:
                            print("📦 Current block is full - creating new block...")

                            # Create new block for this transaction
                            newBlockID = hashlib.sha256(
                                str(datetime.now()).encode()
                            ).hexdigest()
                            newBlock = {
                                "transactions": {},
                                "blockInception": datetime.now().strftime(
                                    "%Y-%m-%d %H:%M:%S.%f"
                                ),
                                "blockSigned": "not signed",
                                "hashCode": "not signed",
                                "previousHash": recentBlock["hashCode"]
                                if recentBlock["hashCode"] != "not signed"
                                else "pending",
                                "nonce": "0",
                                "count": 0,
                                "difficulty": get_current_difficulty(),
                                "merkleRoot": "",
                            }

                            redchain[newBlockID] = newBlock
                            recentBlockID = newBlockID
                            recentBlock = newBlock
                            recentCount = 0

                        print("📝 Adding transaction to current block...")
                        # Add Transaction To Current Block
                        redchain[recentBlockID]["transactions"][newTX.ID] = {
                            "sender": newTX.sender,
                            "sender_public_key": newTX.sender_pk,
                            "receiver": newTX.receiver,
                            "receiver_public_key": newTX.receiver_pk,
                            "amount": newTX.amount,
                            "fee": newTX.fee,
                            "timestamp": newTX.timestamp,
                        }
                        # Update Block Count
                        redchain[recentBlockID]["count"] = len(
                            redchain[recentBlockID]["transactions"]
                        )
                        print(
                            f"📊 Block Count: {redchain[recentBlockID]['count']}/{txpb}"
                        )

                        if redchain[recentBlockID]["count"] >= txpb:
                            print(
                                "⚠️  Block is now full! Use 'MineBlock' (command 12) to mine it."
                            )
                        elif redchain[recentBlockID]["count"] == 1:
                            print(
                                "💡 Tip: You can mine this block anytime with 'MineBlock' (command 12)"
                            )

                        # NOTE: Balances are NOT updated here - transactions are pending until mined
                        # In Bitcoin, only confirmed (mined) transactions affect balances

                        g.seek(0)
                        json.dump(redchain, g, indent=4)
                        g.truncate()

                        time.sleep(1)
                        print("\n✅ Transaction Added to Block (Pending Mining)!")
                        print(f"🆔 TxID: {newTX.ID}")
                        print(f"💰 Amount: {newTX.amount} {TICKER_SYMBOL}")
                        print(f"💸 Fee: {newTX.fee} {TICKER_SYMBOL}")
                        print(f"📊 Total Cost: {total_cost} {TICKER_SYMBOL}")
                        print(
                            f"⚠️  Transaction is PENDING - balances won't change until block is mined!"
                        )

                        print(f"\n📚 EDUCATIONAL NOTE:")
                        print(
                            f"In {CURRENCY_NAME}, transactions must be mined (confirmed) to become final."
                        )
                        print(
                            f"Until then, they sit in the 'mempool' as pending transactions."
                        )
                        print(
                            f"Use 'MineBlock' (command 12) to confirm this transaction!"
                        )

                    else:
                        print(
                            f"❌ Insufficient {CURRENCY_NAME}. Need: {total_cost:.8f} {TICKER_SYMBOL}, Have: {senderBalance:.8f} {TICKER_SYMBOL}"
                        )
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
    if not check_initialization():
        return

    try:
        with open("Chain.json", "r") as f:
            redchain = json.load(f)

        txID = input("What is the Transaction ID? ")
        counter = 0

        for blockID in redchain.keys():
            counter = counter + 1

            if txID in redchain[blockID]["transactions"].keys():
                tx = redchain[blockID]["transactions"][txID]

                if redchain[blockID]["hashCode"] != "not signed":
                    print("\n📋 TRANSACTION DETAILS:")
                    print("=" * 50)
                    print(f"🆔 Transaction ID: {txID}")
                    print(f"👤 Sender: {tx['sender']}")
                    print(f"👤 Receiver: {tx['receiver']}")
                    print(f"💰 Amount: {tx['amount']} {TICKER_SYMBOL}")
                    if "fee" in tx:
                        print(f"💸 Fee: {tx['fee']} {TICKER_SYMBOL}")
                    print(f"⏰ Time: {tx['timestamp']}")
                    print(f"📦 Block Hash: {redchain[blockID]['hashCode']}")
                    print(f"🎲 Nonce: {redchain[blockID]['nonce']}")
                    return
                else:
                    print("⏳ The block for this transaction has not yet been mined.")
                    return

        if counter >= len(redchain):
            print("❌ Transaction ID not found")

    except Exception as e:
        print(f"❌ Error: {e}")


def ReviewUserTransactionHistory():
    if not check_initialization():
        return

    try:
        with open("Chain.json", "r") as f:
            redchain = json.load(f)

        alias = input("What is your Alias? ")
        resultCount = 0

        print(f"\n📋 TRANSACTION HISTORY FOR: {alias}")
        print("=" * 80)

        for blockID in redchain.keys():
            for txID in redchain[blockID]["transactions"]:
                tx = redchain[blockID]["transactions"][txID]

                if alias == tx["sender"] or alias == tx["receiver"]:
                    tx_type = "SENT" if alias == tx["sender"] else "RECEIVED"
                    counterparty = (
                        tx["receiver"] if alias == tx["sender"] else tx["sender"]
                    )

                    print(f"\n📝 {tx_type} TRANSACTION:")
                    print(f"   🆔 ID: {txID}")
                    print(
                        f"   👤 {'To' if tx_type == 'SENT' else 'From'}: {counterparty}"
                    )
                    print(f"   💰 Amount: {tx['amount']} {TICKER_SYMBOL}")
                    if "fee" in tx and tx_type == "SENT":
                        print(f"   💸 Fee: {tx['fee']} REDCoin")
                    print(f"   ⏰ Time: {tx['timestamp']}")
                    print(f"   📦 Block: {blockID[:16]}...")
                    resultCount += 1

        if resultCount == 0:
            print(f"❌ No transactions found for alias: {alias}")
        else:
            print(f"\n📊 Total transactions: {resultCount}")

    except Exception as e:
        print(f"❌ Error: {e}")


def ViewBlock():
    if not check_initialization():
        return

    try:
        with open("Chain.json", "r") as f:
            redchain = json.load(f)

        print("🔍 BLOCK LOOKUP")
        print("1. BlockID")
        print("2. HashCode")
        response = input("Choose lookup method (1 or 2): ")

        if response in ["1", "BlockID"]:
            blockID = input("Enter BlockID: ")
            if blockID in redchain.keys():
                display_block_info(blockID, redchain[blockID])
            else:
                print("❌ Block not found")

        elif response in ["2", "HashCode"]:
            hashcode = input("Enter HashCode: ")
            found = False

            for blockID in redchain.keys():
                if hashcode == redchain[blockID]["hashCode"]:
                    display_block_info(blockID, redchain[blockID])
                    found = True
                    break

            if not found:
                print("❌ Block with that hash not found")

    except Exception as e:
        print(f"❌ Error: {e}")


def display_block_info(blockID, block):
    """Helper function to display block information"""
    print(f"\n📦 BLOCK INFORMATION:")
    print("=" * 50)
    print(f"🆔 BlockID: {blockID}")
    print(f"📅 Created: {block['blockInception']}")
    print(f"✅ Signed: {block['blockSigned']}")
    print(f"🔐 Hash: {block['hashCode']}")
    print(f"🔗 Previous Hash: {block['previousHash']}")
    print(f"🎲 Nonce: {block['nonce']}")
    print(f"📊 Transaction Count: {block['count']}")
    if "merkleRoot" in block:
        print(f"🌳 Merkle Root: {block['merkleRoot']}")
    if "blockHeight" in block:
        print(f"📏 Block Height: {block['blockHeight']}")

    print(f"\n💳 TRANSACTIONS:")
    print("-" * 50)

    for txID, tx in block["transactions"].items():
        print(f"🆔 {txID}")
        print(f"   👤 {tx['sender']} → {tx['receiver']}")
        print(f"   💰 {tx['amount']} {TICKER_SYMBOL}")
        if "fee" in tx:
            print(f"   💸 Fee: {tx['fee']} REDCoin")
        print(f"   ⏰ {tx['timestamp']}")
        print()


# Initialize the cryptocurrency experience
def load_or_initialize():
    global CURRENCY_NAME, TICKER_SYMBOL, GENESIS_MESSAGE, FOUNDER_ALIAS

    if not os.path.exists("Chain.json") or not os.path.exists("Users.json"):
        initialize_cryptocurrency()
    else:
        # Ask if user wants to reinitialize
        print("🔍 Existing cryptocurrency found!")
        choice = (
            input("Press R to reinitialize or any other key to continue: ")
            .strip()
            .upper()
        )
        if choice == "R":
            initialize_cryptocurrency()
            return

    # Load user's cryptocurrency settings
    try:
        with open("Chain.json", "r") as f:
            chain_data = json.load(f)
            genesis = chain_data.get("GENESISBLOCK", {})
            GENESIS_MESSAGE = genesis.get("message", "")
            CURRENCY_NAME = genesis.get("currency_name", "YourCoin")
            TICKER_SYMBOL = genesis.get("ticker_symbol", "YRC")

        with open("Users.json", "r") as f:
            users_data = json.load(f)
            FOUNDER_ALIAS = list(users_data.keys())[0] if users_data else ""

    except:
        initialize_cryptocurrency()


load_or_initialize()

# now, to clear the screen
cls()

print(f"🚀 Welcome to {CURRENCY_NAME}! 🚀")
print(f"🎓 Your Personal Cryptocurrency Experience")
print("=" * 60)
print(f"Founder: {FOUNDER_ALIAS} | Currency: {CURRENCY_NAME} ({TICKER_SYMBOL})")
print("=" * 60)

while play:
    print("\n🎯 Available Commands:")
    print("=" * 40)
    print(" 1. 👤 CreateNewUser")
    print(" 2. 💰 ViewBalance")
    print(" 3. 🔐 ViewPublicKey")
    print(" 4. 🔐 ViewPrivateKey")
    print(" 5. 👥 NumberOfUsers")
    print(" 6. 👥 ViewAllAccounts")
    print(" 7. 💰 NewTransaction")
    print(" 8. 🔍 ReviewTransaction")
    print(" 9. 🔍 ReviewUserTransactionHistory")
    print("10. 🔍 ValidateChain")
    print("11. 📦 ViewBlock")
    print("12. ⛏️  MineBlock")
    print("13. ⚙️  ViewDifficulty")
    print("14. 🔓 HackDemo")
    print("15. 🚫 Quit")
    print("=" * 40)

    selection = input("\n> Enter command number or name: ").strip()

    if selection in ["CreateNewUser", "1"]:
        cls()
        CreateNewUser()

    elif selection in ["ViewBalance", "2"]:
        cls()
        ViewBalance()

    elif selection in ["ViewPublicKey", "3"]:
        cls()
        ViewPublicKey()

    elif selection in ["ViewPrivateKey", "4"]:
        cls()
        ViewPrivateKey()

    elif selection in ["NumberOfUsers", "5"]:
        cls()
        NumberOfUsers()

    elif selection in ["ViewAllAccounts", "6"]:
        cls()
        ViewAllAccounts()

    elif selection in ["NewTransaction", "7"]:
        cls()
        NewTransaction()

    elif selection in ["ReviewTransaction", "8"]:
        cls()
        ReviewTransaction()

    elif selection in ["ReviewUserTransactionHistory", "9"]:
        cls()
        ReviewUserTransactionHistory()

    elif selection in ["ValidateChain", "10"]:
        cls()
        ValidateChain()

    elif selection in ["ViewBlock", "11"]:
        cls()
        ViewBlock()

    elif selection in ["MineBlock", "12"]:
        cls()
        MineBlock()

    elif selection in ["ViewDifficulty", "13"]:
        cls()
        ViewDifficulty()

    elif selection in ["HackDemo", "14"]:
        cls()
        HackDemo()

    elif selection in ["Quit", "15"]:
        play = False
        cls()
        print("🔴 Thanks for learning about blockchain with REDCoin! 🔴")
        print("📚 Remember: This was educational - real Bitcoin is much more secure!")
        print("👋 Goodbye!")

    else:
        print("❌ Invalid selection. Please try again.")
