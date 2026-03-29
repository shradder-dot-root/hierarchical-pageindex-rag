# Contributing to Hierarchical PageIndex - Vectorless RAG

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- System information (OS, Python version, Ollama version)
- Error messages or logs

### Suggesting Features

Feature suggestions are welcome! Please create an issue with:
- Clear description of the feature
- Use case and motivation
- Proposed implementation (if applicable)

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/YourFeature
   ```

3. **Make your changes**
   - Follow existing code style
   - Add comments for complex logic
   - Update documentation if needed

4. **Test your changes**
   - Ensure the app runs without errors
   - Test with different PDF files
   - Verify tree structure is built correctly

5. **Commit your changes**
   ```bash
   git commit -m "Add: Brief description of your changes"
   ```
   
   Use conventional commit messages:
   - `Add:` for new features
   - `Fix:` for bug fixes
   - `Update:` for improvements
   - `Docs:` for documentation changes

6. **Push to your fork**
   ```bash
   git push origin feature/YourFeature
   ```

7. **Create a Pull Request**
   - Provide clear description of changes
   - Reference related issues
   - Explain testing performed

## 📝 Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings for functions
- Keep functions focused and modular
- Use type hints where appropriate

Example:
```python
def build_tree_node(pages: List[Dict[str, any]], 
                   start_idx: int, 
                   end_idx: int, 
                   node_id: str, 
                   depth: int) -> Dict[str, any]:
    """
    Build a tree node from a range of pages.
    
    Args:
        pages: List of page dictionaries
        start_idx: Starting page index
        end_idx: Ending page index
        node_id: Unique identifier for the node
        depth: Current depth in the tree
        
    Returns:
        Dictionary representing the tree node
    """
    # Implementation
```

## 🧪 Testing

Before submitting a PR:
- Test with small PDFs (< 10 pages)
- Test with large PDFs (> 50 pages)
- Test with different Ollama models
- Verify caching works correctly
- Check error handling

## 📚 Documentation

When adding features:
- Update README.md if needed
- Add comments in code
- Update SETUP_GUIDE.md if installation changes
- Include usage examples

## 🌲 Project Structure

Understanding the codebase:
- `main.py` - Streamlit UI and session management
- `pdf_loader.py` - PDF text extraction
- `chunker.py` - Tree structure builder
- `retriever.py` - Tree navigation and retrieval
- `llm.py` - Ollama API interface
- `config.py` - Configuration parameters

## 💡 Areas for Contribution

We especially welcome contributions in:
- Performance optimization
- Better tree structure algorithms
- Support for more document formats
- UI/UX improvements
- Better error handling
- Documentation improvements
- Test coverage
- Multi-language support

## ❓ Questions?

If you have questions about contributing:
- Check existing issues and discussions
- Create a new issue with your question
- Be specific and provide context

## 🙏 Thank You!

Every contribution helps make this project better. We appreciate your time and effort!

---

**Happy Contributing! 🚀**
