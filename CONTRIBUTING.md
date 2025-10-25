# Contributing to MineFlow

Thank you for your interest in contributing to MineFlow! We welcome contributions from the community.

## 🎯 Ways to Contribute

### 1. Report Bugs
- Open an issue on GitHub
- Include steps to reproduce
- Include your system info (OS, Python version)
- Include error messages and logs

### 2. Suggest Features
- Open an issue with [Feature Request] tag
- Describe the use case
- Explain why it would be valuable
- Consider implementation details

### 3. Submit Code
- Fork the repository
- Create a feature branch
- Make your changes
- Submit a pull request
- Follow the guidelines below

### 4. Improve Documentation
- Fix typos or unclear sections
- Add examples
- Translate to other languages
- Create tutorials or videos

### 5. Add New Coins
- Research the coin's mining software
- Test thoroughly
- Update documentation
- Submit PR with working implementation

## 🔧 Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/mineflow.git
cd mineflow

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start development server
python manage.py runserver
```

## 📝 Code Guidelines

### Python Code
- Follow PEP 8 style guide
- Use meaningful variable names
- Add docstrings to functions
- Keep functions focused and small
- Add comments for complex logic

### Django Specific
- Use Django ORM, avoid raw SQL
- Follow Django naming conventions
- Use Django's built-in security features
- Add migrations for model changes

### Testing
- Test your changes manually
- Add automated tests if possible
- Verify on multiple platforms if applicable

## 🚀 Pull Request Process

1. **Before Submitting**
   - Test your changes thoroughly
   - Update documentation if needed
   - Check for PEP 8 compliance
   - Ensure no new linter errors

2. **PR Description**
   - Clearly describe what changed
   - Explain why the change is needed
   - Reference related issues
   - Include screenshots if UI changes

3. **Review Process**
   - Maintainers will review your PR
   - Address any feedback
   - Make requested changes
   - Be patient and respectful

4. **Merging**
   - Maintainer will merge when approved
   - Your contribution will be credited
   - Thank you! 🎉

## 🎨 Adding New Coins

To add support for a new cryptocurrency:

1. **Research**
   - Mining algorithm
   - Compatible mining software
   - Pool compatibility
   - Wallet address format

2. **Implementation**
   - Update `portal/views.py` to handle new coin
   - Add miner command generation
   - Update templates to show new coin
   - Test thoroughly

3. **Documentation**
   - Update README.md
   - Add coin-specific guide
   - Include profitability info
   - List recommended pools

4. **Example Structure**
   ```python
   def generate_miner_script_for_COIN(wallet, pool, worker):
       # Your implementation
       pass
   ```

## 🐛 Bug Fix Process

1. **Reproduce** the bug
2. **Identify** the root cause
3. **Fix** the issue
4. **Test** the fix thoroughly
5. **Document** what was fixed
6. **Submit** PR with clear description

## 💡 Feature Development

1. **Discuss** in an issue first
2. **Plan** the implementation
3. **Develop** the feature
4. **Test** extensively
5. **Document** usage
6. **Submit** PR

## 🤝 Code of Conduct

### Our Standards
- Be respectful and inclusive
- Welcome newcomers
- Accept constructive criticism
- Focus on what's best for the community
- Show empathy towards others

### Unacceptable Behavior
- Harassment or discrimination
- Trolling or insulting comments
- Publishing others' private information
- Any illegal activity
- Removing or bypassing dev fee without disclosure

## 📧 Contact

- GitHub Issues: For bugs and features
- Email: your-email@example.com
- Discord: [Your Discord Server]

## 🙏 Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Credited in release notes
- Appreciated by the community

Thank you for making MineFlow better! ⛏️💎

