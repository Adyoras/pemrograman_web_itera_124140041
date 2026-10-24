import PropTypes from "prop-types";

export const bookShape = PropTypes.shape({
  id: PropTypes.string.isRequired,
  title: PropTypes.string.isRequired,
  author: PropTypes.string.isRequired,
  status: PropTypes.oneOf(["owned", "reading", "wishlist"]).isRequired,
  createdAt: PropTypes.string,
});
