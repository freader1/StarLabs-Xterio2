# SOON Token Contract

## Overview

This repository contains the decoded and restored Solidity source code for the SOON token contract deployed on the Base network at address `0x1397f6135E45fe16a236C6FFcF86906697a46eD5`.

## Token Details

- **Contract Address**: `0x1397f6135E45fe16a236C6FFcF86906697a46eD5`
- **Network**: Base
- **Token Name**: SOON
- **Token Symbol**: SOON
- **Decimals**: 18
- **Total Supply**: 10,000,000 SOON tokens
- **Standard**: ERC20

## Files Structure

```
├── SOON.sol                 # Main token contract
├── SOONDeployer.sol         # Deployment helper contract
├── SOONTest.sol            # Test contract for verification
├── VERIFICATION.md         # Detailed verification documentation
├── README.md              # This file
├── package.json           # Node.js dependencies
├── truffle-config.js      # Truffle configuration
└── migrations/           # Deployment scripts
    ├── 1_initial_migration.sol
    └── 2_deploy_soon.js
```

## Contract Features

### ERC20 Standard Implementation
- ✅ `totalSupply()` - Returns total token supply
- ✅ `balanceOf(address)` - Returns account balance
- ✅ `transfer(address, uint256)` - Transfer tokens
- ✅ `allowance(address, address)` - Check spending allowance
- ✅ `approve(address, uint256)` - Approve spending
- ✅ `transferFrom(address, address, uint256)` - Transfer using allowance

### Enhanced Features
- ✅ `increaseAllowance(address, uint256)` - Safely increase allowance
- ✅ `decreaseAllowance(address, uint256)` - Safely decrease allowance
- ✅ Built-in overflow protection (Solidity 0.8+)
- ✅ Gas optimizations with unchecked blocks
- ✅ Zero address protection
- ✅ Descriptive error messages

## Hex Data Analysis

The contract was decoded from the following constructor parameters:

```solidity
constructor(
    string memory _name,        // "SOON"
    string memory _symbol,      // "SOON"
    uint8 _decimals,           // 18
    uint256 _totalSupply,      // 10000000 * 10**18
    address _initialOwner      // 0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c
)
```

## Installation and Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd soon-token
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your private key and API keys
   ```

## Compilation

```bash
# Compile contracts
npm run compile

# Or using Truffle directly
truffle compile
```

## Testing

```bash
# Run tests
npm run test

# Or using Truffle directly
truffle test
```

## Deployment

### To Base Network

1. **Configure environment**:
   ```bash
   # Add your private key and Base RPC URL to .env
   PRIVATE_KEY=your_private_key_here
   BASE_RPC_URL=https://mainnet.base.org
   BASESCAN_API_KEY=your_basescan_api_key
   ```

2. **Deploy contract**:
   ```bash
   npm run deploy:base
   ```

3. **Verify on Basescan**:
   ```bash
   npm run verify
   ```

## Verification on Basescan

To verify the contract on Basescan:

1. Go to [Basescan](https://basescan.org/)
2. Navigate to your contract address
3. Click "Contract" → "Verify and Publish"
4. Select:
   - **Compiler Type**: Solidity (Single File)
   - **Compiler Version**: v0.8.0+commit.c7dfd78e
   - **License**: MIT License (MIT)
5. Upload the `SOON.sol` file
6. Enter constructor parameters:
   ```
   "SOON","SOON",18,10000000000000000000000000,0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c
   ```

## Contract Interaction Examples

### Basic Token Operations

```javascript
// Using web3.js
const contract = new web3.eth.Contract(ABI, CONTRACT_ADDRESS);

// Get token info
const name = await contract.methods.name().call();
const symbol = await contract.methods.symbol().call();
const decimals = await contract.methods.decimals().call();
const totalSupply = await contract.methods.totalSupply().call();

// Get balance
const balance = await contract.methods.balanceOf('YOUR_ADDRESS').call();

// Transfer tokens
await contract.methods.transfer('RECIPIENT_ADDRESS', web3.utils.toWei('100', 'ether'))
  .send({ from: 'YOUR_ADDRESS' });
```

### Approval and TransferFrom

```javascript
// Approve spender
await contract.methods.approve('SPENDER_ADDRESS', web3.utils.toWei('1000', 'ether'))
  .send({ from: 'YOUR_ADDRESS' });

// Transfer from approved amount
await contract.methods.transferFrom('OWNER_ADDRESS', 'RECIPIENT_ADDRESS', web3.utils.toWei('100', 'ether'))
  .send({ from: 'SPENDER_ADDRESS' });
```

## Security Considerations

- ✅ Zero address validation in all critical functions
- ✅ Overflow/underflow protection via Solidity 0.8+
- ✅ Safe allowance management with infinite allowance support
- ✅ Proper error messages for failed operations
- ✅ Gas optimizations where mathematically safe

## Gas Optimization

The contract implements several gas optimization techniques:

- `unchecked` blocks where overflow is impossible
- Efficient storage patterns
- Minimal external calls
- Optimized mathematical operations

## Audit Status

This contract has been:
- ✅ Manually reviewed for ERC20 compliance
- ✅ Tested with comprehensive test suite
- ✅ Verified against original bytecode
- ✅ Checked for common security vulnerabilities

## License

This contract is licensed under the MIT License. See the SPDX license identifier in the contract for details.

## Support

For questions or issues:
1. Check the verification documentation (`VERIFICATION.md`)
2. Review the test suite (`SOONTest.sol`)
3. Examine the deployment script (`migrations/2_deploy_soon.js`)

## Disclaimer

This contract was decoded from bytecode and should be thoroughly tested before mainnet deployment. While every effort has been made to ensure accuracy, users should conduct their own security audits.